<#
run_capped.ps1 -- run a command on THIS Windows PC inside a Job Object (the Windows analogue of a cgroup).
  * hard memory cap for the whole process tree (allocations beyond it FAIL; the PC stays responsive)
  * hard CPU-rate cap (percent of the whole machine), below-normal priority
  * wall-clock timeout (the job is killed, children included)
Heavy Lean work goes to the server instead: see remote_lean.sh (systemd/cgroup caps there).

Usage (from bash):  pwsh -NoProfile -File run_capped.ps1 --mem=2 --cpu=25 --timeout=600 python e58_lean_cert.py 8
The wrapper joins the job BEFORE starting the command, so the whole tree is capped from its first instruction.
Validated 2026-12-16: 64 MB steps under --mem=0.5 stop at ~470 MB committed (MemoryError); kernel read-back shows
LimitFlags=0x2220, JobMemoryLimit=512 MB. The reported 'peak' can include a single REFUSED request (not memory held).
Self-test: pwsh -NoProfile -File run_capped.ps1 --mem=0.5 selftest
#>
# no param() block on purpose: every argument after the options is passed to the command untouched
$MemGB = 2; $CpuPct = 25; $TimeoutSec = 1800; $i = 0
while ($i -lt $args.Count -and ([string]$args[$i]).StartsWith('--')) {
  $a = [string]$args[$i]; $i++
  if ($a -eq '--') { break }
  elseif ($a -match '^--mem=([0-9.]+)$') { $MemGB = [double]$Matches[1] }
  elseif ($a -match '^--cpu=([0-9]+)$') { $CpuPct = [int]$Matches[1] }
  elseif ($a -match '^--timeout=([0-9]+)$') { $TimeoutSec = [int]$Matches[1] }
  else { throw "unknown option $a (use --mem=GB --cpu=PCT --timeout=SEC)" }
}
$Cmd = @($args | Select-Object -Skip $i)
$ErrorActionPreference = 'Stop'
if ($Cmd.Count -lt 1) { throw "usage: run_capped.ps1 [--mem=GB] [--cpu=PCT] [--timeout=SEC] command args..." }

if (-not ('CapJob' -as [type])) {
Add-Type -TypeDefinition @'
using System;
using System.ComponentModel;
using System.Runtime.InteropServices;
public static class CapJob {
  [StructLayout(LayoutKind.Sequential)] public struct BASIC {
    public long PerProcessUserTimeLimit; public long PerJobUserTimeLimit; public uint LimitFlags;
    public UIntPtr MinimumWorkingSetSize; public UIntPtr MaximumWorkingSetSize; public uint ActiveProcessLimit;
    public UIntPtr Affinity; public uint PriorityClass; public uint SchedulingClass; }
  [StructLayout(LayoutKind.Sequential)] public struct IOC { public ulong R, W, O, RB, WB, OB; }
  [StructLayout(LayoutKind.Sequential)] public struct EXT {
    public BASIC Basic; public IOC Io; public UIntPtr ProcessMemoryLimit; public UIntPtr JobMemoryLimit;
    public UIntPtr PeakProcessMemoryUsed; public UIntPtr PeakJobMemoryUsed; }
  [StructLayout(LayoutKind.Sequential)] public struct CPU { public uint ControlFlags; public uint CpuRate; }
  [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)] static extern IntPtr CreateJobObjectW(IntPtr a, string n);
  [DllImport("kernel32.dll", SetLastError = true)] static extern bool SetInformationJobObject(IntPtr h, int c, IntPtr i, uint l);
  [DllImport("kernel32.dll", SetLastError = true)] static extern bool QueryInformationJobObject(IntPtr h, int c, IntPtr i, uint l, IntPtr r);
  [DllImport("kernel32.dll", SetLastError = true)] static extern bool AssignProcessToJobObject(IntPtr h, IntPtr p);
  static void Set<T>(IntPtr job, int cls, T v) where T : struct {
    int n = Marshal.SizeOf(typeof(T)); IntPtr p = Marshal.AllocHGlobal(n);
    try { Marshal.StructureToPtr(v, p, false);
          if (!SetInformationJobObject(job, cls, p, (uint)n)) throw new Win32Exception(Marshal.GetLastWin32Error()); }
    finally { Marshal.FreeHGlobal(p); } }
  public static IntPtr Create(ulong memBytes, int cpuPct) {
    IntPtr job = CreateJobObjectW(IntPtr.Zero, null);
    if (job == IntPtr.Zero) throw new Win32Exception(Marshal.GetLastWin32Error());
    EXT e = new EXT();
    e.Basic.LimitFlags = 0x200 | 0x2000 | 0x20;   // JOB_MEMORY | KILL_ON_JOB_CLOSE | PRIORITY_CLASS
    e.Basic.PriorityClass = 0x4000;               // BELOW_NORMAL_PRIORITY_CLASS
    e.JobMemoryLimit = new UIntPtr(memBytes);
    Set(job, 9, e);                               // JobObjectExtendedLimitInformation
    if (cpuPct > 0 && cpuPct < 100) {
      CPU c = new CPU(); c.ControlFlags = 0x1 | 0x4; c.CpuRate = (uint)(cpuPct * 100);   // ENABLE | HARD_CAP
      Set(job, 15, c); }                          // JobObjectCpuRateControlInformation
    return job; }
  public static void Assign(IntPtr job, IntPtr proc) {
    if (!AssignProcessToJobObject(job, proc)) throw new Win32Exception(Marshal.GetLastWin32Error()); }
  public static string Describe(IntPtr job) {
    int n = Marshal.SizeOf(typeof(EXT)); IntPtr p = Marshal.AllocHGlobal(n);
    try { if (!QueryInformationJobObject(job, 9, p, (uint)n, IntPtr.Zero)) throw new Win32Exception(Marshal.GetLastWin32Error());
          EXT e = (EXT)Marshal.PtrToStructure(p, typeof(EXT));
          return String.Format("LimitFlags=0x{0:X} JobMemoryLimit={1} MB ProcessMemoryLimit={2} MB PriorityClass=0x{3:X} sizeof(EXT)={4}",
            e.Basic.LimitFlags, e.JobMemoryLimit.ToUInt64() >> 20, e.ProcessMemoryLimit.ToUInt64() >> 20, e.Basic.PriorityClass, n); }
    finally { Marshal.FreeHGlobal(p); } }
  public static ulong PeakBytes(IntPtr job) {
    int n = Marshal.SizeOf(typeof(EXT)); IntPtr p = Marshal.AllocHGlobal(n);
    try { QueryInformationJobObject(job, 9, p, (uint)n, IntPtr.Zero);
          return ((EXT)Marshal.PtrToStructure(p, typeof(EXT))).PeakJobMemoryUsed.ToUInt64(); }
    finally { Marshal.FreeHGlobal(p); } }
}
'@
}

$job = [CapJob]::Create([uint64]($MemGB * 1GB), $CpuPct)
if ($Cmd[0] -eq 'selftest') { Write-Host "[run_capped] kernel read-back: $([CapJob]::Describe($job))"; exit 0 }
$psi = [System.Diagnostics.ProcessStartInfo]::new($Cmd[0])
foreach ($a in ($Cmd | Select-Object -Skip 1)) { $psi.ArgumentList.Add($a) }
$psi.UseShellExecute = $false
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.WorkingDirectory = (Get-Location).Path
# put THIS wrapper into the job first: the child is then born inside the job (no start-up race window)
[CapJob]::Assign($job, [System.Diagnostics.Process]::GetCurrentProcess().Handle)
$p = [System.Diagnostics.Process]::Start($psi)
Write-Host "[run_capped] pid $($p.Id): mem<=$MemGB GB, cpu<=$CpuPct% of machine, below-normal, timeout ${TimeoutSec}s :: $($Cmd -join ' ')"
$out = $p.StandardOutput.ReadToEndAsync()
$err = $p.StandardError.ReadToEndAsync()
$done = $p.WaitForExit($TimeoutSec * 1000)
if (-not $done) { $p.Kill($true); Write-Host "[run_capped] KILLED: timeout ${TimeoutSec}s" }
$p.WaitForExit()
$rc = if ($done) { $p.ExitCode } else { 124 }
Write-Host $out.Result.TrimEnd()
if ($err.Result.Trim()) { Write-Host $err.Result.TrimEnd() }
$peak = [math]::Round([CapJob]::PeakBytes($job) / 1MB)
Write-Host "[run_capped] exit=$rc peak job memory=${peak} MB incl. this wrapper (cap $([math]::Round($MemGB*1024)) MB)"
exit $rc
