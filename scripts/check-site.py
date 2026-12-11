"""Check local links, metadata, accessible markup, and discovery-file consistency.

Run from any directory with Python 3. Uses only the standard library.
This complements Lighthouse and manual browser checks; it is not a WCAG audit.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://aether-creative-studio.github.io/portola-student-print-studio/'
PAGES = ['index.html', 'design-system.html']


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.nodes, self.ids, self.scripts = [], {}, []
        self.script = None
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.nodes.append((tag, attrs))
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, f'Duplicate id: {attrs["id"]}'
            self.ids[attrs['id']] = (tag, attrs)
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.script = ''

    def handle_data(self, data):
        if self.script is not None:
            self.script += data

    def handle_endtag(self, tag):
        if tag == 'script' and self.script is not None:
            self.scripts.append(json.loads(self.script))
            self.script = None


pages = {name: Page(ROOT / name) for name in PAGES}
checks = 0


def local_link(url, source):
    """Resolve internal links under the actual project subdirectory."""
    global checks
    resolved = urljoin(BASE + source, url)
    if not resolved.startswith(BASE):
        return
    parsed = urlsplit(resolved)
    relative = unquote(parsed.path[len(urlsplit(BASE).path):]) or 'index.html'
    target = (ROOT / relative).resolve()
    assert target.is_relative_to(ROOT), f'Escaping path: {url}'
    assert target.is_file(), f'Broken link in {source}: {url}'
    if parsed.fragment and relative in pages:
        assert parsed.fragment in pages[relative].ids, f'Missing fragment in {source}: {url}'
    checks += 1


for name, page in pages.items():
    source = (ROOT / name).read_text()
    expected = BASE if name == 'index.html' else BASE + name
    metas = {a['name']: a.get('content', '') for t, a in page.nodes if t == 'meta' and 'name' in a}
    og = {a['property']: a.get('content', '') for t, a in page.nodes if t == 'meta' and 'property' in a}
    canonical = [a['href'] for t, a in page.nodes if t == 'link' and a.get('rel') == 'canonical']
    assert canonical == [expected]
    assert 50 <= len(metas['description']) <= 170
    assert 'noindex' not in metas['robots']
    assert og['og:url'] == expected
    for key in ['og:title', 'og:description', 'og:site_name', 'og:type', 'og:image', 'og:image:alt']:
        assert og.get(key), f'Missing {key} in {name}'
    assert metas['twitter:card'] == 'summary_large_image'
    assert metas['twitter:image:alt']
    assert sum(t == 'h1' for t, _ in page.nodes) == 1
    assert any(t == 'html' and a.get('lang') == 'en' for t, a in page.nodes)
    assert any(t == 'main' and a.get('tabindex') == '-1' for t, a in page.nodes)
    assert len(page.scripts) == 1
    graph = page.scripts[0]['@graph']
    assert page.scripts[0]['@context'] == 'https://schema.org'
    assert len({node['@id'] for node in graph}) == len(graph)
    assert any(n['@id'] == expected + '#webpage' and n['url'] == expected for n in graph)
    for tag, attrs in page.nodes:
        for key in ['href', 'src']:
            if attrs.get(key):
                local_link(attrs[key], name)
        for candidate in attrs.get('srcset', '').split(','):
            if candidate.strip():
                local_link(candidate.strip().split()[0], name)
        for key in ['aria-labelledby', 'aria-describedby']:
            for ref in attrs.get(key, '').split():
                assert ref in page.ids, f'Unresolved {key}: {ref}'
        if tag == 'img':
            assert 'alt' in attrs and 'width' in attrs and 'height' in attrs
        if tag == 'label' and 'for' in attrs:
            assert attrs['for'] in page.ids
        if tag in ['input', 'textarea'] and attrs.get('type') not in ['radio', 'checkbox']:
            assert any(t == 'label' and a.get('for') == attrs.get('id') for t, a in page.nodes), f'Missing label: {attrs}'
    for match in re.findall(r'url\([\'"]?([^\)\'\"]+)', (ROOT / 'styles.css').read_text()):
        local_link(match, name)
    if name == 'index.html':
        faq = next(n for n in graph if n['@type'] == 'FAQPage')
        visible = []
        for block in re.findall(r'<details id="faq-\d+"[^>]*>(.*?)</details>', source, re.S):
            question = re.search(r'<summary>(.*?)</summary>', block, re.S)[1]
            answer = ' '.join(re.sub('<[^>]+>', '', p) for p in re.findall(r'<p>(.*?)</p>', block, re.S))
            visible.append((question, answer))
        structured = [(q['name'], q['acceptedAnswer']['text']) for q in faq['mainEntity']]
        assert visible == structured, 'FAQ schema and visible answers differ'

for name in ['llms.txt', 'index.md', 'design-system.md']:
    text = (ROOT / name).read_text()
    assert text.startswith('# ')
    for url in re.findall(r'\]\(([^)]+)\)', text):
        local_link(url, name)
locs = [n.text for n in ET.parse(ROOT / 'sitemap.xml').findall('.//{*}loc')]
assert locs == [BASE, BASE + 'design-system.html']
for url in locs:
    local_link(url, 'sitemap.xml')
for name in ['Fraunces-OFL.txt', 'PublicSans-OFL.txt']:
    assert (ROOT / 'assets/fonts' / name).is_file()
print(f'PASS: both pages; {checks} internal links/assets; metadata; JSON-LD/FAQ parity; labels/ARIA references; sitemap; agent text links; font licenses.')
