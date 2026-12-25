# collatzAI memory guard (2026-12-21): the pod has memory.oom.group=1, so any process pushing the container past its
# 32 GB cgroup kills the WHOLE workspace. Cap every python of this venv with RLIMIT_DATA (kernel-enforced; unlike
# RLIMIT_AS it is compatible with CUDA/CuPy, whose huge reservations are PROT_NONE). Allocations beyond the cap raise
# MemoryError instead of killing the box. Override for a justified big job: COLLATZ_DATA_GB=20 python ...
import os, resource
try:
    _gb = float(os.environ.get("COLLATZ_DATA_GB", "12"))
    _cap = int(_gb * (1 << 30))
    _soft, _hard = resource.getrlimit(resource.RLIMIT_DATA)
    if _soft == resource.RLIM_INFINITY or _soft > _cap:
        resource.setrlimit(resource.RLIMIT_DATA, (_cap, _hard if _hard != resource.RLIM_INFINITY and _hard < _cap else _hard))
except Exception:
    pass
