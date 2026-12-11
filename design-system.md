# Design Guide | Student Print Studio

> Colors, fonts, and artwork notes for the Portola Business Club example project, with instructions for editing and publishing Student Print Studio.

Website: https://aether-creative-studio.github.io/portola-student-print-studio/design-system.html

## Colors

| Token | RGB value | Use |
| --- | --- | --- |
| Royal | #0D47D9 | Large areas, buttons, accents |
| Gold | #F2B83C | Decorative details, button backgrounds with navy text |
| Navy | #0B2559 | Text |
| White | #FFFFFF | Light backgrounds, text on royal blue |
| Canvas | #F3F6FC | Pale backgrounds |
| Muted | #4B5A73 | Supporting text |
| Line | #CAD5EA | Borders |

Use white text on royal blue, navy on white, or navy on gold. Avoid small gold text on white or royal blue. Digital colors are references, not ink specifications; request a sample on the chosen material.

## Typography

- Fraunces SemiBold 600: headings and short titles; Georgia fallback.
- Public Sans Regular 400 and SemiBold 600: paragraphs and labels; Arial fallback. Weight 700 is used for occasional emphasis.
- Fonts are included locally as WOFF2 files, with licenses in assets/fonts/.

The approved Business Club lettering is outlined in the supplied SVG and PDF artwork. Use those files rather than retyping the logo.

## Using the logo

Keep the shield, P, bars, leaves, and ribbon in their original proportions. Start with clear space about as tall as the P. For one ink, use a one-color file and keep open areas transparent. Check small lettering at actual size; use the compact shirt design for small placements. Ask the printer whether they need SVG, PDF, or PNG.

## Work with an AI tool

Attach the artwork and guide. Explain the product, finished size, placement, preserved elements, and printing details. For example:

“Use the attached Portola guide and artwork. Help me make [item] at [size] for [use]. Keep the logo and lettering in their original proportions. Use the one-color file for one ink. Show a preview and identify printing details we still need to check.”

The CSS and JSON tokens provide the same design values. Installing a skill is optional.

## Preview, edit, and publish the website

1. Keep the website folder together. For a quick look, open index.html. For a local server, run `python3 -m http.server 8000` in the website folder and open http://localhost:8000. Stop with Control-C. Python 3 is needed, or use an editor's static preview server.
2. Open the folder in any agent that can edit files. Ask it to read docs/AGENT-PROJECT-BRIEF.txt and portola-tokens.json, make your requested change, and preserve the approved artwork and form behavior. A chat-only tool can suggest edits for you to apply.
3. Check both pages at desktop and phone widths, keyboard navigation, the form, copy/save, example prefill, and downloads. Keep metadata, JSON-LD, Markdown references, and llms.txt aligned with the visible content.
4. The current GitHub Pages site publishes the main branch from the repository root. Push approved changes there to update it. For your own copy, select Settings → Pages → Deploy from a branch, your branch, and /(root), or upload the folder contents to another static host. There is no build command, backend, or API key.
5. Check the live URL and keep the previous revision for rollback. An agent can publish only with the tools and account access you provide.

- [Preview and hosting instructions](https://aether-creative-studio.github.io/portola-student-print-studio/docs/WEBSITE-GUIDE.txt)
- [Editing brief](https://aether-creative-studio.github.io/portola-student-print-studio/docs/AGENT-PROJECT-BRIEF.txt)
- [CSS tokens](https://aether-creative-studio.github.io/portola-student-print-studio/portola-tokens.css)
- [JSON tokens](https://aether-creative-studio.github.io/portola-student-print-studio/portola-tokens.json)
- [Design-system download](https://aether-creative-studio.github.io/portola-student-print-studio/downloads/portola-design-system.zip)
- [GitHub source](https://github.com/Aether-Creative-Studio/portola-student-print-studio)
