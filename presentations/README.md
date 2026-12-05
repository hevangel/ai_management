# Presentations

Talks by Horace Chan, published as watchable pages: an embedded video
(slides + narration), subtitles synced to the speech, AI-generated
summary highlights, and the full transcript of the generated speech,
downloadable as a `.txt`.

## Layout

- `presentations.json` — the catalog (slug, title, date, venue, blurb,
  summary highlights, asset file names).
- `index.html` — the index page (generated, do not edit by hand).
- `<slug>/` — one folder per presentation: `index.html` (generated),
  the video (`.mp4`, H.264, with an embedded subtitle stream), the
  WebVTT subtitles (`.vtt`), a poster image, and `transcript.txt`.
- `tools/build_presentations.py` — regenerates both pages from the
  catalog + each folder's `transcript.txt`.

## Adding a presentation

1. Create `presentations/<slug>/` with the video, `.vtt`, poster and
   `transcript.txt` (format: title / author / date lines, then
   `[Section heading]` lines each followed by the section's text).
2. Append an entry to `presentations.json`.
3. Run `python3 presentations/tools/build_presentations.py`.

Like `comics/` and `LinkedIn/`, this section is standalone: it is not
registered in `content.json`, and the root SPA's click interceptor
exempts `presentations/` paths. All URLs are relative (GitHub Pages
serves the site under `/ai_management/`).

## h-bot (first presentation)

"How I Turn Myself into H-bot" — AMD internal tech talk S56, presented
2026-12-03. Slides 1–2 are the talk's own title/introduction slides;
the remaining slides are Horace's comics that the talk was built from
(Multiply Yourself; Stop Talking to Your AI Agent. Start Debugging It.;
Infinite Tokens Theory; Reverse-Engineering AI Capabilities; What level
are you at?; PIP your AI agents.; Levels of AI Literacy; the AI
Delegation Matrix; My AI Communication Protocol; Make a Wish...; and
Maslow's Hierarchy of AI Needs). The narration is AI-generated speech
(Horace's presentation voice from his tutorial series) reading an
edited, professional rewrite of the live talk's transcript; the
audience Q&A at the end of the recording is not included. Subtitle
timings are derived from the generated audio.
