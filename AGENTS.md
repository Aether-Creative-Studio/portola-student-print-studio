# Working on Student Print Studio

Read `README.md`, `docs/AGENT-PROJECT-BRIEF.txt`, and `portola-tokens.json` before making changes.

- Write for middle-school students in plain, neutral language. Keep agency branding and promotional links off the site.
- Use Student Print Studio as the product name and footer on every page. Portola Business Club is the worked example; describe the site as independent.
- This is a buildless static site. Preserve its simple HTML/CSS/JavaScript structure unless the requested change requires otherwise.
- Keep CSS and JSON tokens aligned. Preserve the approved crest and outlined lettering in `assets/`.
- Keep form labels, keyboard focus, responsive layout, prompt generation, copy/save, and example prefill working.
- Keep page metadata, JSON-LD, `llms.txt`, Markdown references, and `sitemap.xml` accurate when the content changes. Run `python3 scripts/check-site.py` and `node --check studio.js` before publishing; see `docs/ACCESSIBILITY-SEO-AEO.md` for the audit process.
- The file picker uses filenames only. It does not upload files. Keep this behavior unless explicitly asked to change it.
- Preview with `python3 -m http.server 8000`. Check desktop and phone widths, a generated prompt, changed-brief handling, links, and downloads.
- Publishing and editing instructions are in `docs/WEBSITE-GUIDE.txt`. Report the files changed and any checks you could not complete.
