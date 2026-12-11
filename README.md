# Portola Student Print Studio

A student print studio for Portola Business Club, with a project prompt builder, banner and merchandise examples, design guidelines, and a reusable AI agent skill. A classroom resource by Aether Creative Studio, built around the students’ approved artwork.

**Live website:** [https://aether-creative-studio.github.io/portola-student-print-studio/](https://aether-creative-studio.github.io/portola-student-print-studio/)

## Preview

This is a static HTML, CSS, and JavaScript website. No build step or package installation is required.

```sh
git clone https://github.com/Aether-Creative-Studio/portola-student-print-studio.git
cd portola-student-print-studio
python3 -m http.server 8000
```

Open **http://localhost:8000**. Stop the server with **Control-C**. Python 3 is needed for this command; an editor’s static preview server also works. You can open `index.html` directly for a quick look.

The form creates a prompt locally. It uses artwork filenames only; attach the actual files in your agent chat. It does not upload artwork or call an AI service.

## What’s included

- `index.html` — project prompt form, banner example, and skill introduction.
- `design-system.html` — colors, typography, artwork guidance, and website instructions.
- `portola-tokens.css` and `portola-tokens.json` — shared design tokens.
- `styles.css` and `studio.js` — responsive styling and prompt behavior.
- `assets/` — approved artwork and banner previews.
- `downloads/` — skill kit, artwork, banner PDFs, and design guide.
- `docs/` — website and agent handoff instructions.

Fraunces and Public Sans load from Google Fonts when online; Georgia and Arial are the fallbacks. Use the supplied outlined logo artwork for the approved lettering.

## Edit with any agent

Open this repository in an agent environment that can edit files, then use this brief:

> Read `docs/AGENT-PROJECT-BRIEF.txt` and `portola-tokens.json`. Update [describe the change]. Preserve the approved artwork and prompt generator. Preview the result at desktop and phone widths, check keyboard navigation and downloads, and report what changed.

Custom-skill support is optional. Agents can read the skill’s instructions and referenced files directly. A chat-only agent can suggest changes for you to apply.

## Publish with GitHub Pages

The site files are already at the repository root, with `.nojekyll` included.

1. Open the repository’s **Settings → Pages**.
2. Set **Source** to **Deploy from a branch**.
3. Choose **main** and **/(root)**, then save.
4. Wait for deployment, open the URL GitHub displays, and check both pages and the downloads.

Future pushes to the publishing branch update the site. Keep relative paths intact if the site is hosted in a subdirectory. See the [official GitHub Pages guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) and [full website instructions](docs/WEBSITE-GUIDE.txt) for more detail.

## Project references

- [Editable merchandise kit in Figma](https://www.figma.com/design/GrpfaBSN2eW906qUFsNmEn/Portola-Middle-School?node-id=78-23)
- [Final project presentation](https://www.figma.com/slides/oKWR4qZVRxU0NxFygiIZUf/Portola-Middle-School---Deliverable?node-id=1-42)
- [Aether Creative Studio](https://www.aethercreative.studio/)

The print downloads retain the project’s provisional production setup. Confirm the printer’s requirements and approve their proof before production.
