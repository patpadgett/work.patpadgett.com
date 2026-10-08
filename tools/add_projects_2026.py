#!/usr/bin/env python3
"""work.patpadgett.com: add the 2026 open-source tools (undo, whom, huh) beside `man corkscrew`.
Idempotent: every replacement is guarded. Run from anywhere: python3 tools/add_projects_2026.py"""
import json, re, pathlib
ROOT = pathlib.Path("/data/pat/2_PUBLISHED/work.patpadgett.com")
P = ROOT / "index.html"
h = P.read_text()
orig = h

NAV_OLD = '<li><a href="#more" data-target="more"><b>6</b>Corkscrew</a></li>'
NAV_NEW = '<li><a href="#more" data-target="more"><b>6</b>Projects</a></li>'
if NAV_OLD in h:
    h = h.replace(NAV_OLD, NAV_NEW)

GH_SVG = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square" '
          'stroke-linejoin="miter" aria-hidden="true"><path d="M12 3a9 9 0 0 0-2.85 17.54c.45.08.6-.2.6-.43v-1.6c-2.5.54-3.03-1.06-3.03-1.06'
          '-.4-1.04-1-1.32-1-1.32-.82-.56.06-.55.06-.55.9.06 1.38.93 1.38.93.8 1.38 2.1.98 2.62.75.08-.58.31-.98.57-1.2-2-.23-4.1-1-4.1-4.45 '
          '0-.98.35-1.79.93-2.42-.1-.23-.4-1.15.09-2.4 0 0 .75-.24 2.47.92a8.6 8.6 0 0 1 4.5 0c1.72-1.16 2.47-.92 2.47-.92.49 1.25.18 2.17.09 '
          '2.4.58.63.93 1.44.93 2.42 0 3.46-2.1 4.22-4.11 4.44.32.28.61.83.61 1.67v2.48c0 .24.15.52.61.43A9 9 0 0 0 12 3z"/></svg>')

APROPOS = f'''
      <p class="sh">APROPOS</p>
      <p class="apropos-note">Three more tools shipped in 2026, all Python 3 standard library only, MIT, with tests:</p>
      <dl class="apropos" aria-label="Open-source tools released in 2026">
        <div><dt><a href="https://github.com/patpadgett/undo" rel="noopener">undo</a> (1)</dt><dd>the shell undo button: journal-of-inverses wrappers for mv, cp, rm, chmod, chown, ln, mkdir and rmdir that work out the reverse operation before the real command runs, trash-protect deletes and replay the inverse on demand. 18 unit tests plus a shell suite.</dd></div>
        <div><dt><a href="https://github.com/patpadgett/whom" rel="noopener">whom</a> (1)</dt><dd>who should I ask about this file, and are they awake? Ranks contributors from git history with a recency-weighted score, infers each person&rsquo;s local time from their commits and flags who is likely asleep. On PyPI as <code>whom-cli</code>.</dd></div>
        <div><dt><a href="https://github.com/patpadgett/huh" rel="noopener">huh</a> (1)</dt><dd>what is this string? Paste an epoch, JWT, cron line, chmod mode, exit code, CIDR, UUID, base64 or hash and get the plausible readings ranked, each with the Unix one-liner that reproduces it. 56 detectors, 110 tests in GitHub Actions, on PyPI as <code>whatsthis</code>.</dd></div>
      </dl>
      <p class="sh">SEE ALSO</p>'''

SEE_ALSO_OLD = '\n      <p class="sh">SEE ALSO</p>'
if 'class="apropos"' not in h and SEE_ALSO_OLD in h:
    h = h.replace(SEE_ALSO_OLD, APROPOS, 1)

SEE_OLD = ('github.com/patpadgett/corkscrew</a> &middot; <a href="https://en.wikipedia.org/wiki/Corkscrew_(program)" rel="noopener">Corkscrew (program) on Wikipedia</a></p>')
SEE_NEW = ('github.com/patpadgett/corkscrew</a> &middot; <a href="https://en.wikipedia.org/wiki/Corkscrew_(program)" rel="noopener">Corkscrew (program) on Wikipedia</a> '
           '&middot; <a href="https://github.com/patpadgett?tab=repositories&amp;sort=pushed" rel="noopener">all repositories</a></p>')
if SEE_OLD in h and 'all repositories' not in h:
    h = h.replace(SEE_OLD, SEE_NEW, 1)

# headings: the section is about projects now, not only corkscrew
H2_OLD = '<h2 id="h-more">Corkscrew</h2>'
H2_NEW = '<h2 id="h-more">Corkscrew <span class="h2-sub">and the 2026 tools</span></h2>'
if H2_OLD in h:
    h = h.replace(H2_OLD, H2_NEW, 1)

CSS_MARK = "/* ---- apropos: 2026 tools ---- */"
CSS = f'''
{CSS_MARK}
.man .apropos-note {{ color: var(--ph-70); }}
.man .apropos {{ padding-left: 4ch; margin-top: .35rem; max-width: 62ch; }}
.man .apropos div {{ display: grid; grid-template-columns: 9ch minmax(0, 1fr); gap: 0 1ch; padding: .35rem 0; }}
.man .apropos dt {{ color: var(--ph); text-shadow: var(--glow); overflow-wrap: anywhere; }}
.man .apropos dt a {{ display: inline-block; padding: .3rem 0; margin: -.3rem 0; line-height: 1.5; min-height: 24px; }}
.man .apropos dd {{ color: var(--fg); overflow-wrap: anywhere; }}
.man .apropos code {{ color: var(--amber); }}
.h2-sub {{ color: var(--ph-70); font-weight: 400; font-size: .7em; }}
@media (max-width: 30rem) {{ .man .apropos div {{ grid-template-columns: 1fr; }} }}
'''
if CSS_MARK not in h:
    h = h.replace("</style>", CSS + "</style>", 1)

# JSON-LD: the three tools as SoftwareApplication under subjectOf (array) + knowsAbout
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
d = json.loads(m.group(1))
if isinstance(d.get("subjectOf"), dict):
    d["subjectOf"] = [d["subjectOf"]]
have = {x.get("name") for x in d["subjectOf"]}
author = {"@type": "Person", "name": "Patrick Padgett"}
TOOLS = [
    ("undo", "https://github.com/patpadgett/undo", None, "DeveloperApplication", "Linux, BSD, macOS",
     "The shell undo button: journal-of-inverses wrappers for mv, cp, rm, chmod, chown, ln, mkdir and rmdir."),
    ("whom", "https://github.com/patpadgett/whom", "https://pypi.org/project/whom-cli/", "DeveloperApplication", "Linux, BSD, macOS",
     "Who to ask about this file, and are they awake: contributor ranking and local-time inference from git history."),
    ("huh", "https://github.com/patpadgett/huh", "https://pypi.org/project/whatsthis/", "DeveloperApplication", "Linux, BSD, macOS",
     "What is this string? Ranked readings of timestamps, tokens, cron lines, modes, hashes, colours and addresses, offline, with the Unix one-liner that reproduces each answer."),
]
for name, url, same, cat, os_, desc in TOOLS:
    if name in have:
        continue
    app = {"@type": "SoftwareApplication", "name": name, "url": url, "applicationCategory": cat,
           "operatingSystem": os_, "description": desc, "datePublished": "2026", "license": "https://opensource.org/licenses/MIT",
           "programmingLanguage": "Python", "author": author}
    if same:
        app["sameAs"] = same
    d["subjectOf"].append(app)
ka = d.setdefault("knowsAbout", [])
for k in ("Python 3 command-line tools", "pytest"):
    if k not in ka:
        ka.append(k)
new_ld = json.dumps(d, ensure_ascii=False)
h = h[:m.start(1)] + new_ld + h[m.end(1):]

# sanity gates
assert "***" not in h, "secret-mask artefact"
json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
assert h.count('class="apropos"') == 1
for name in ("undo", "whom", "huh"):
    assert f"github.com/patpadgett/{name}" in h, name
if h != orig:
    P.write_text(h)
    print("written", P, len(orig), "->", len(h))
else:
    print("no change")
