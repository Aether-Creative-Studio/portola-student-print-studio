# Portola Student Print Studio: website checks

Reviewed December 10-11, 2026. Scope: the project planner and design guide.

## Lighthouse

Lighthouse 13.8.0, Chrome headless, default simulated mobile throttling. The initial live scores were:

| Page | Performance | Accessibility | Best practices | SEO |
| --- | ---: | ---: | ---: | ---: |
| Project planner | 82 | 96 | 100 | 100 |
| Design guide | 98 | 100 | 100 | 100 |

The updated local preview scored 100 in all four categories on both pages. The final standard live measurements were:

| Page / profile | Performance | Accessibility | Best practices | SEO |
| --- | ---: | ---: | ---: | ---: |
| Project planner / mobile | 98 | 100 | 100 | 100 |
| Project planner / desktop | 100 | 100 | 100 | 100 |
| Design guide / mobile | 100 | 100 | 100 | 100 |
| Design guide / desktop | 100 | 100 | 100 | 100 |

An earlier post-change standard mobile run on the planner also reached 100. Additional runs with the newer agentic-browsing category enabled returned performance scores of 95, 96, and 99 on the desktop planner, and 96 on both mobile pages; the other categories remained 100. These are different test profiles and are retained in the raw reports, rather than selecting only the best run. Scores are lab measurements, not a guarantee for every device or connection. No checks were disabled to obtain a higher score.

The design-guide HTML, CSS, and assets were unchanged after its standard live measurements. The final planner measurement includes its additional desktop hero-image preload. Full reports are saved in the handoff folder's `08 Website Audit`, outside the public website source.

Performance changes: self-hosted WOFF2 fonts with preload and swap; no third-party runtime font requests; lossless WebP display copies of the complex tote/sticker vectors; original SVG masters retained; prioritized desktop hero artwork; reserved image dimensions and lazy loading for lower-page images.

## Accessibility

- Corrected the small gold-on-blue label to white for sufficient contrast.
- Removed a header ARIA label that omitted part of its visible name.
- Kept a single main heading, semantic landmarks, labeled fields, native radio groups and checkboxes, native disclosure controls, descriptive artwork alternatives, and empty alternatives for decorative images inside a named illustration.
- Connected form hints and status to their controls, identified the required field, and made the skip-link destination focusable.
- Preserved keyboard focus indicators and live prompt status. Scripted scrolling respects reduced motion; product choices remain distinguishable in forced-colors mode.
- Added a no-JavaScript explanation. Prompt generation stays disabled until the script loads, preventing an accidental form submission without it.

Lighthouse is an automated check, not a complete WCAG certification. The printable artwork PDFs and ZIP contents were not retagged as accessible documents; the HTML design guide provides the guidance in text.

Manual browser checks passed: skip-link focus, radio arrow keys, prompt generation and focus, stale-answer handling, clipboard contents, saved text download, banner prefill, FAQ keyboard disclosure, desktop layout, and mobile layouts at 390 and 320 CSS pixels without horizontal overflow. The guide was also checked at 390 pixels. This was keyboard and accessibility-tree inspection, not a full screen-reader compatibility evaluation.

## SEO and metadata

Both pages have unique titles/descriptions, absolute canonical URLs, indexable robots metadata, Open Graph and Twitter card fields, an actual share image with dimensions/description, theme color, language, and existing browser/touch icons. The sitemap lists the two canonical HTML pages. There are no invented ratings, reviews, author credentials, or official school-site claims.

The local checker passed 91 internal link/asset references, metadata, labels and ARIA references, JSON-LD/visible-FAQ consistency, the sitemap, text references, and font-license presence. All 33 checked live URLs returned successfully and matched the local files, including downloads and fonts.

The repository is a GitHub Pages project under `/portola-student-print-studio/`. Crawler rules are read only from the host-root `https://aether-creative-studio.github.io/robots.txt`, which returned 404 during this review. That permits crawling by default. The project's own `robots.txt` is a template for future domain-root hosting; it cannot control this host. GitHub Pages also controls HTTP cache/security headers. The audit does not change another repository or hosting configuration.

If you manage Search Console for this URL, submit the project's `sitemap.xml` there. Search indexing and eligibility cannot be confirmed from a Lighthouse score alone.

## AEO and agent-readable content

- JSON-LD describes the website, project prompt tool, visible FAQs, design guide, and visible guide breadcrumb. FAQ answers match the actual HTML. This does not promise a search rich result.
- `llms.txt` provides an overview and links to relevant text, assets, and instructions under the project path.
- `index.md` and `design-system.md` provide clean text versions; HTML advertises them with alternate links and points to `llms.txt` with a describedby link.
- All explain that the form works locally, uses filenames only, and calls no AI service. Printer settings remain provisional.

The live JSON-LD passed the Schema.org validator on both pages with **0 errors and 0 warnings**. The newer Lighthouse agentic-browsing category scored 100 for its applicable accessibility-tree and layout-stability checks. WebMCP and ARD checks were not applicable; no such integration was added. Its llms.txt audit looks only at the host root, so it marked that check not applicable on this project URL. The actual project-path llms.txt was checked directly, linked from both HTML pages, and verified live with the other resources.

`llms.txt` is an optional convention for agents that support it. Google Search does not use it to improve rankings or AI-search visibility. Keep these references accurate rather than adding keywords or unsupported claims.

## Repeat the checks

Run the dependency-free file check from the repository:

```sh
python3 scripts/check-site.py
node --check studio.js
python3 -m http.server 8000
```

Check both pages at desktop and phone widths. Use Tab and arrow keys, generate a prompt, edit an answer and regenerate, copy/save, load the banner example, and open the downloads. Check the guide's native disclosure controls. Keep schema and text references aligned when editing.

For a new live Lighthouse report, with Chrome and Node available:

```sh
npx lighthouse https://aether-creative-studio.github.io/portola-student-print-studio/ --only-categories=performance,accessibility,best-practices,seo --output=html --output-path=./lighthouse-mobile.html
```

Run again for `design-system.html`. Add `--preset=desktop` for desktop measurements. Review the actual failed audits; don't disable checks to raise the score. Avoid committing generated report HTML to the public website.

## References

- [Lighthouse overview](https://developer.chrome.com/docs/lighthouse/overview)
- [Lighthouse accessibility scoring](https://developer.chrome.com/docs/lighthouse/accessibility/scoring)
- [Google AI-search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Robots.txt location and scope](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt)
- [llms.txt proposal](https://llmstxt.org/)
- [Schema.org WebApplication](https://schema.org/WebApplication)
- [Schema.org LearningResource](https://schema.org/LearningResource)
