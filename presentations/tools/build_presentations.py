#!/usr/bin/env python3
"""Build the Presentations pages from presentations/presentations.json.

Generates:
  presentations/index.html        — index of all presentations
  presentations/<slug>/index.html — one page per presentation: embedded
                                    video with a subtitle track, an
                                    AI-generated summary, and the full
                                    transcript (also downloadable as
                                    <slug>/transcript.txt).

Each presentation folder holds its own assets (video, .vtt, poster,
transcript.txt). To add a presentation: create the folder with its
assets, append an entry to presentations.json, rerun this script.

Like comics/ and LinkedIn/, this section is standalone: it is NOT
registered in content.json, and the root SPA's click interceptor
exempts presentations/ paths so navigation stays native.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent  # presentations/

THEME_SCRIPT = """<script>
(function () {
  try {
    var t = localStorage.getItem('aimgmt-theme');
    if (t !== 'dark' && t !== 'light') {
      t = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }
    document.documentElement.dataset.theme = t;
  } catch (e) {}
})();
</script>"""

CSS = """
  :root {
    color-scheme: light;
    --bg: #ffffff;
    --text: #1a1a1a;
    --muted: #6b6b6b;
    --line: #d8d8d8;
    --btn-bg: #f4f4f4;
    --btn-hover: #e7e7e7;
    --link: #0b5394;
    --panel: #fafafa;
  }
  html[data-theme="dark"] {
    color-scheme: dark;
    --bg: #16181d;
    --text: #e8e6e1;
    --muted: #9a958c;
    --line: #3a3d44;
    --btn-bg: #22252b;
    --btn-hover: #2c3038;
    --link: #7db3e8;
    --panel: #1d2026;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; background: var(--bg); color: var(--text);
    font-family: "Lucida Grande", "Lucida Sans Unicode", "Lucida Sans", system-ui, sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  .wrap { max-width: 920px; margin: 0 auto; padding: 18px 16px 60px; }
  .topbar { display: flex; justify-content: space-between; align-items: baseline; font-size: 13px; margin-bottom: 6px; }
  .topbar a { color: var(--link); text-decoration: none; }
  .topbar a:hover { text-decoration: underline; }
  h1.site { font-size: 30px; margin: 10px 0 2px; letter-spacing: .5px; text-align: center; }
  .sub { text-align: center; color: var(--muted); font-size: 14px; margin: 0 0 8px; }
  h1.talk { font-size: 26px; margin: 14px 0 4px; line-height: 1.25; }
  .meta { color: var(--muted); font-size: 14px; margin: 0 0 14px; }
  video { width: 100%; height: auto; background: #000; border: 1px solid var(--line); border-radius: 6px; }
  video::cue { background: transparent; background-color: rgba(0, 0, 0, 0); color: #ffffff; font-weight: 600;
    text-shadow: -1px -1px 0 #000, 1px -1px 0 #000, -1px 1px 0 #000, 1px 1px 0 #000, 0 0 6px rgba(0, 0, 0, 0.9); }
  .ccbar { margin: 10px 0 0; }
  .ccbtn { padding: 5px 12px; border: 1.5px solid var(--text); border-radius: 3px; background: var(--btn-bg); color: var(--text); font-size: 13px; font-weight: 600; cursor: pointer; }
  .ccbtn:hover { background: var(--btn-hover); }
  .ainote { font-size: 13px; color: var(--muted); background: var(--panel); border: 1px solid var(--line); border-radius: 6px; padding: 10px 12px; margin: 12px 0 4px; }
  h2 { font-size: 20px; margin: 30px 0 10px; }
  ul.highlights { margin: 0; padding-left: 22px; font-size: 15px; line-height: 1.65; }
  ul.highlights li { margin-bottom: 7px; }
  .dl { display: inline-block; padding: 6px 14px; border: 1.5px solid var(--text); border-radius: 3px; background: var(--btn-bg); color: var(--text); font-size: 14px; font-weight: 600; text-decoration: none; }
  .dl:hover { background: var(--btn-hover); }
  .transcript h3 { font-size: 16px; margin: 20px 0 6px; }
  .transcript p { font-size: 15px; line-height: 1.7; margin: 0 0 10px; }
  .card { display: flex; gap: 16px; border: 1px solid var(--line); border-radius: 8px; padding: 14px; margin: 16px 0; background: var(--panel); text-decoration: none; color: var(--text); }
  .card:hover { border-color: var(--muted); }
  .card img { width: 260px; max-width: 42%; height: auto; border-radius: 4px; align-self: flex-start; }
  .card h3 { margin: 2px 0 6px; font-size: 19px; }
  .card .meta { margin: 0 0 8px; }
  .card p { margin: 0; font-size: 14px; line-height: 1.6; color: var(--text); }
  @media (max-width: 560px) { .card { flex-direction: column; } .card img { max-width: 100%; width: 100%; } }
"""


def esc(s):
    return html.escape(s or "", quote=True)


def transcript_html(txt):
    """Render transcript.txt: '[Heading]' lines become <h3>, other
    blocks become <p>. The first three lines (title/author/date) are
    skipped — the page header already carries them."""
    lines = txt.splitlines()
    body = []
    buf = []
    started = False

    def flush():
        if buf:
            body.append("<p>" + esc(" ".join(buf)) + "</p>")
            buf.clear()

    for line in lines:
        line = line.strip()
        if line.startswith("[") and line.endswith("]"):
            started = True
            flush()
            body.append("<h3>" + esc(line[1:-1]) + "</h3>")
        elif not started:
            continue
        elif line == "":
            flush()
        else:
            buf.append(line)
    flush()
    return "\n      ".join(body)


def index_page(pres):
    cards = []
    for p in pres:
        cards.append(f"""    <a class="card" href="{esc(p['slug'])}/">
      <img src="{esc(p['slug'])}/{esc(p['poster'])}" alt="{esc(p['title'])}">
      <span>
        <h3>{esc(p['title'])}</h3>
        <p class="meta">{esc(p['date_display'])} · {esc(p['venue'])}</p>
        <p>{esc(p['blurb'])}</p>
      </span>
    </a>""")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Presentations — AI Management</title>
<meta name="description" content="Talks and presentations by Horace Chan, with video, subtitles and transcripts.">
{THEME_SCRIPT}
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="topbar"><a href="../">&larr; AI Management</a><span></span></div>
  <h1 class="site">Presentations</h1>
  <p class="sub">Talks by Horace Chan — watch the video, read the highlights, or download the full transcript.</p>
{chr(10).join(cards)}
</div>
</body>
</html>
"""


def detail_page(p):
    tpath = ROOT / p["slug"] / p["transcript"]
    transcript = transcript_html(tpath.read_text(encoding="utf-8")) if tpath.exists() else "<p>(Transcript coming soon.)</p>"
    highlights = "\n        ".join(f"<li>{esc(h)}</li>" for h in p.get("summary", []))
    duration = f" · {esc(p['duration'])}" if p.get("duration") else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])} — Presentations — AI Management</title>
<meta name="description" content="{esc(p['blurb'])}">
{THEME_SCRIPT}
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="topbar"><a href="../">&larr; All presentations</a><a href="../../">AI Management</a></div>
  <h1 class="talk">{esc(p['title'])}</h1>
  <p class="meta">Horace Chan · {esc(p['date_display'])} · {esc(p['venue'])}{duration}</p>
  <video controls preload="metadata" poster="{esc(p['poster'])}" playsinline>
    <source src="{esc(p['video'])}" type="video/mp4">
    <track kind="subtitles" src="{esc(p['vtt'])}" srclang="en" label="English" default>
    Your browser does not support the video tag.
  </video>
  <div class="ccbar"><button class="ccbtn" id="ccbtn" type="button">Subtitles: On</button></div>
  <p class="ainote">{esc(p.get('ai_note', ''))}</p>
  <h2>Summary highlights</h2>
  <ul class="highlights">
        {highlights}
  </ul>
  <h2>Full transcript</h2>
  <p><a class="dl" href="{esc(p['transcript'])}" download>Download transcript (.txt)</a></p>
  <div class="transcript">
      {transcript}
  </div>
</div>
<script>
(function () {{
  var v = document.querySelector('video');
  var b = document.getElementById('ccbtn');
  if (!v || !b) return;
  var on = true;
  function apply() {{
    if (v.textTracks && v.textTracks.length) {{
      v.textTracks[0].mode = on ? 'showing' : 'hidden';
    }}
    b.textContent = 'Subtitles: ' + (on ? 'On' : 'Off');
  }}
  b.addEventListener('click', function () {{ on = !on; apply(); }});
  apply();
}})();
</script>
</body>
</html>
"""


def main():
    data = json.loads((ROOT / "presentations.json").read_text(encoding="utf-8"))
    pres = data["presentations"]
    (ROOT / "index.html").write_text(index_page(pres), encoding="utf-8")
    for p in pres:
        out = ROOT / p["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(detail_page(p), encoding="utf-8")
    print(f"built index + {len(pres)} presentation page(s)")


if __name__ == "__main__":
    main()
