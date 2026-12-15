"""The documentation of the Slim Framework."""

import glob, os, re
from html import escape
from urllib.parse import urljoin, urlparse
import yaml
from .common import CACHE, Page, cached, clone, read, slugify, text
from .markdown import render

DOCSET = 'Slim_Framework'
VERSION = 'v4'
SITE = 'https://www.slimframework.com/'
DOCS = 'docs/' + VERSION


def download():
    clone('https://github.com/slimphp/Slim-Website.git', 'website')


def menu():
    """The navigation of the documentation: (title, items)"""
    for default in yaml.safe_load(read('website', '_config.yml'))['defaults']:
        if 'docs-' + VERSION in default['values']:
            return [(group['title'], group['items']) for group in default['values']['docs-' + VERSION]]
    raise SystemExit('no menu found for %s' % DOCS)


def load_page(file):
    _, meta, content = read(file).split('---\n', 2)
    name = os.path.relpath(file, os.path.join(CACHE, 'website', DOCS))[:-len('.md')]
    # Jekyll and kramdown syntax
    content = re.sub(r'\{% (end)?raw %\}', '', content)
    content = re.sub(r'<figure markdown="1">|</figure>', r'\n\g<0>\n', content).replace(' markdown="1"', '')
    title = yaml.safe_load(meta)['title']
    page = Page(name + '.html', title, '%s%s/%s.html' % (SITE, DOCS, name), '<h1>%s</h1>%s' % (escape(title), render(content)), sections=True)
    for tag in page.soup.select('.alert'):
        if 'Slim 3 Docs' in tag.get_text():
            tag.extract()
    for img in page.soup.find_all('img', src=True):
        url = urljoin(page.url, img['src'])
        if url.startswith(SITE):
            path = urlparse(url).path.lstrip('/')
            target = 'images/' + os.path.basename(path)
            page.files[target] = cached('website', *path.split('/'))
            img['src'] = '../' * name.count('/') + target
    return page


def load():
    pages = {}
    for file in sorted(glob.glob(os.path.join(CACHE, 'website', DOCS, '**', '*.md'), recursive=True)):
        with open(file, encoding='utf-8') as fp:
            if 'window.location.replace' in fp.read():
                continue  # redirect to another page
        page = load_page(file)
        pages[page.path] = page
    pages['documentation.html'] = pages.pop('index.html')
    pages['documentation.html'].path = 'documentation.html'

    html = '<h1>Slim Framework</h1>'
    for group, items in menu():
        links = ''
        for url, title in items:
            if not url.startswith('/' + DOCS):
                continue  # external documentation
            path, _, anchor = url[len(DOCS) + 1:].lstrip('/').partition('#')
            path = path[:-len('.md')] + '.html' if path else 'documentation.html'
            if path not in pages:
                raise SystemExit('%s: page not found' % url)
            if anchor and anchor not in {slugify(text(tag)) for tag in pages[path].soup.find_all(['h2', 'h3', 'h4'])}:
                print('%s: section not found, using the page' % url)  # outdated in the menu
                anchor = ''
            target = path + ('#' + anchor if anchor else '')
            pages[path].entries.append(('%s - %s' % (group, title), 'Guide', target))
            links += '<li><a href="%s">%s</a></li>' % (target, escape(title))
        html += '<h2>%s</h2><ul>%s</ul>' % (escape(group), links)
    for page in pages.values():
        if not page.entries:
            page.entries.append((page.name, 'Guide', page.path))  # not part of the menu
    return [*pages.values(), Page('index.html', 'Slim Framework', None, html)]
