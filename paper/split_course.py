"""Split paper/tangent_pairs_course.html (the single source) into one page per chapter: paper/course/ch1..ch4.html.

Each chapter page gets the shared <head> (with its own title and search meta), a course bar linking all four chapters,
its own sections, and only the figure-script segments whose element ids it contains. Cross-chapter anchors (#ch2,
#c5, #hw3, ...) become links to the other chapter's artifact URL plus the anchor. Artifact URLs are read from
paper/course/urls.json ({"1": url, ...}); a missing URL leaves the link as a local anchor.
Usage: python3 split_course.py    (then check each page with the shot script and publish)
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "tangent_pairs_course.html")
OUT = os.path.join(HERE, "course")
os.makedirs(OUT, exist_ok=True)
src = open(SRC, encoding="utf-8").read()
urls = {}
up = os.path.join(OUT, "urls.json")
if os.path.exists(up):
    urls = json.load(open(up))

NAMES = {1: "Chapter I. Tangent pairs at minus one", 2: "Chapter II. How long must a tangent pair be?",
         3: "Chapter III. Exact twins at E₁", 4: "Chapter IV. The geometry of collisions"}
SHORT = {1: "I. Tangent pairs at −1", 2: "II. How long must a pair be?", 3: "III. Exact twins at E₁",
         4: "IV. The geometry of collisions"}
SEARCH = {
    1: "Chapter I of an illustrated four-chapter course, in a relaxed chalkboard lecture style, on random 3-adic numbers built from random words: boxes mod 3^n, counting collisions, the collapse at the point -1, tangent pairs and a ladder of thresholds, with a live histogram and a homework sheet of open problems.",
    2: "Chapter II of an illustrated course on random 3-adic numbers: how long a tangent pair of words must be, with two rulers (Chebyshev at the top, Lucas at the bottom), a live Chebyshev squeeze, splitting, and a homework sheet.",
    3: "Chapter III of an illustrated course on random 3-adic numbers: exact collisions of words at an algebraic point E1, lattice paths and a mirror, a live renewal budget, and a homework sheet.",
    4: "Chapter IV of an illustrated course on random 3-adic numbers: the geometry of the set of all collisions, lattice paths and a mirror, atoms, the collision locus in the complex plane, a state machine, the two rulers, a homework sheet and a source map.",
}

head_end = src.index("</head>")
head = src[:head_end]
body_start = src.index("<body>") + len("<body>")
main_open = src.index("<main>")
main_close = src.index("</main>")
script_start = src.index("<script src=", main_close)
tail_scripts = src[script_start:src.index("</body>")]

# chapter 1 top matter: header + nav (before <main>)
top1 = src[body_start:main_open]
main = src[main_open + len("<main>"):main_close]
marks = {k: main.index(f'id="ch{k}"') for k in (2, 3, 4)}
# back up to the start of the <section that carries id="chK"
for k in marks:
    marks[k] = main.rindex("<section", 0, marks[k])
parts = {1: main[:marks[2]], 2: main[marks[2]:marks[3]], 3: main[marks[3]:marks[4]], 4: main[marks[4]:]}

# which chapter owns each anchor id
owner = {}
for k, html in parts.items():
    for i in re.findall(r'\bid="([A-Za-z0-9_-]+)"', html):
        owner.setdefault(i, k)
for i in re.findall(r'\bid="([A-Za-z0-9_-]+)"', top1):
    owner.setdefault(i, 1)

# script: split the main inline script into segments at "// ----" markers
m = re.search(r"<script>\n\{\n(.*)\n\}\n</script>", tail_scripts, re.S)
assert m, "main inline script not found"
inner = m.group(1)
segs = re.split(r"(?m)^(?=// ----)", inner)
seg_ids_pre = lambda s: set(re.findall(r'getElementById\("([^"]+)"\)', s))
prelude, segs = segs[0], segs[1:]
while segs and not seg_ids_pre(segs[0]):
    prelude += segs.pop(0)          # the math renderer and any other id-free setup stay in every page
lib_scripts = tail_scripts[:m.start()]
seg_ids_pre = None


def seg_ids(s):
    return set(re.findall(r'getElementById\("([^"]+)"\)', s))


def relink(html, k):
    def sub(mo):
        a = mo.group(1)
        kk = owner.get(a)
        if a.startswith("ch") and a[2:].isdigit():
            kk = int(a[2:])
        if kk is None or kk == k or str(kk) not in urls:
            return mo.group(0)
        target = urls[str(kk)] + ("" if a == f"ch{kk}" else "#" + a)
        return f'href="{target}"'
    return re.sub(r'href="#([A-Za-z0-9_-]+)"', sub, html)


def bar(k):
    links = []
    for j in (1, 2, 3, 4):
        if j == k:
            links.append(f'<a href="#top" aria-current="page"><strong>{SHORT[j]}</strong></a>')
        else:
            u = urls.get(str(j), f"#ch{j}")
            links.append(f'<a href="{u}">{SHORT[j]}</a>')
    return ('<nav class="scroll band" id="top" style="padding-block:10px" aria-label="Course chapters">'
            '<span class="soft" style="flex:none;margin-inline-end:.6em">Tangent pairs, a course in four chapters:</span>'
            + "".join(links) + "</nav>\n")


for k in (1, 2, 3, 4):
    body_html = (top1 if k == 1 else "") + parts[k]
    ids = set(re.findall(r'\bid="([A-Za-z0-9_-]+)"', body_html))
    keep = [s for s in segs if seg_ids(s) and seg_ids(s) <= ids]
    drop = [s for s in segs if seg_ids(s) & ids and not seg_ids(s) <= ids]
    assert not drop, (k, [s[:60] for s in drop])
    nolink = [s[:50] for s in segs if not seg_ids(s)]
    assert not nolink, nolink
    script = "<script>\n{\n" + prelude + "".join(keep) + "\n}\n</script>\n"
    h = head
    h = re.sub(r"<title>.*?</title>", f"<title>{NAMES[k]}</title>", h, flags=re.S)
    h = re.sub(r'<meta name="claude:search" content="[^"]*">', f'<meta name="claude:search" content="{SEARCH[k]}">', h)
    page = (h + "</head>\n<body>\n" + bar(k) + relink(top1 if k == 1 else "", k)
            + "<main>\n" + relink(parts[k], k) + "\n</main>\n" + bar(k).replace('id="top" ', '') + lib_scripts + script + "</body>\n</html>\n")
    open(os.path.join(OUT, f"ch{k}.html"), "w", encoding="utf-8").write(page)
    print(k, len(page), "bytes, script segments", len(keep))
