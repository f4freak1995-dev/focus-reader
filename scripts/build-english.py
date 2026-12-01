"""Generate static English pages from the Chinese website and reviewed translations.

No remote service or third-party dependency. Fail on untranslated Chinese strings.
Run from any directory: python scripts/build-english.py
"""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import hashlib

ROOT = Path(__file__).resolve().parent.parent
TRANSLATIONS = json.loads((ROOT / 'translations.en.json').read_text(encoding='utf-8'))
ASSETS = {'styles.css', 'site.js', 'language.js', 'icon.svg', 'wordmark.svg', 'read/', 'LICENSE.txt',
          'THIRD_PARTY_NOTICES.md', 'DEPENDENCY_LICENSES.txt'}
CJK = re.compile(r'[\u3400-\u9fff]')

# Localized editorial excerpts are independent of the UI translation table.
ENGLISH_SAMPLE = json.loads((ROOT / 'scripts' / 'english-reading-sample.json').read_text(encoding='utf-8'))

VERSIONED_FILES = ('site.js', 'language.js', 'styles.css')

def canonical_asset(value):
    """Recognize only this site's three local versioned JS/CSS resources."""
    match = re.fullmatch(r'(?:\.\./)?(?:assets/)?(site|language|styles)(?:\.[a-f0-9]{12})?\.(js|css)', value)
    if match:
        filename = match[1] + '.' + match[2]
        if filename in VERSIONED_FILES: return filename
    return value

def prepare_assets():
    directory = ROOT / 'assets'
    directory.mkdir(exist_ok=True)
    result = {}
    for filename in VERSIONED_FILES:
        content = (ROOT / filename).read_text(encoding='utf-8').replace('\r\n', '\n').encode('utf-8')
        stem, suffix = filename.rsplit('.', 1)
        version = hashlib.sha256(content).hexdigest()[:12]
        target = f'assets/{stem}.{version}.{suffix}'
        (ROOT / target).write_bytes(content)
        result[filename] = target
    return result

def version_links(source, versions):
    def replace(match):
        filename = canonical_asset(match[2])
        return match[1] + versions.get(filename, match[2]) + match[3]
    return re.sub(r'((?:src|href)=")([^"]+)(")', replace, source)


def translate(value):
    key = value.strip()
    if key in TRANSLATIONS:
        prefix = value[:len(value) - len(value.lstrip())]
        suffix = value[len(value.rstrip()):]
        return prefix + TRANSLATIONS[key] + suffix
    if CJK.search(value):
        raise ValueError(f'Missing translation: {value!r}')
    return value

class EnglishPage(HTMLParser):
    def __init__(self, name):
        super().__init__(convert_charrefs=False)
        self.output = []
        self.name = name
        self.sample_depth = 0

    def start(self, tag, attrs, close):
        translated = []
        language = dict(attrs).get('data-language')
        slot = dict(attrs).get('data-sample-slot')
        for key, value in attrs:
            if value is not None:
                if slot == 'source' and key == 'href': value = ENGLISH_SAMPLE['source_url']
                elif tag == 'html' and key == 'lang': value = 'en'
                elif key == 'href' and language:
                    value = ('../' if language == 'zh' else '') + self.name + '?lang=' + language
                elif key in ('aria-label', 'title', 'alt') or (tag == 'meta' and key == 'content'):
                    value = translate(value)
                elif key in ('src', 'href') and canonical_asset(value) in VERSIONED_FILES:
                    value = '../' + self.versions[canonical_asset(value)]
                elif key == 'href' and value == 'read/?lang=zh': value = '../read/?lang=en'
                elif key == 'href' and value == 'read/third-party.html': value = '../read/third-party.html'
                elif key in ('src', 'href') and value in ASSETS: value = '../' + value
                elif key == 'href' and value == 'https://support.apple.com/zh-cn/102445':
                    value = 'https://support.apple.com/en-us/102445'
            translated.append(key if value is None else f'{key}="{escape(value, quote=True)}"')
        self.output.append('<' + tag + (' ' + ' '.join(translated) if translated else '') + close)

    def handle_starttag(self, tag, attrs):
        if self.sample_depth:
            self.sample_depth += 1
            return
        self.start(tag, attrs, '>')
        slot = dict(attrs).get('data-sample-slot')
        if slot:
            if slot == 'text':
                paragraphs = []
                sentence_index = 0
                for paragraph in ENGLISH_SAMPLE[slot]:
                    sentences = re.findall(r'.+?(?:[.!?][\"”]?(?=\s|$)|$)', paragraph)
                    spans = []
                    for sentence in sentences:
                        spans.append(f'<span class="s{sentence_index % 3 + 1}">{escape(sentence, quote=False)}</span>')
                        sentence_index += 1
                    paragraphs.append('<p class="sample-paragraph">' + ''.join(spans) + '</p>')
                value = '\n'.join(paragraphs)
            else:
                value = escape(ENGLISH_SAMPLE[slot], quote=False)
            self.output.append(value)
            self.sample_depth = 1

    def handle_startendtag(self, tag, attrs):
        if not self.sample_depth: self.start(tag, attrs, '/>')

    def handle_endtag(self, tag):
        if self.sample_depth:
            self.sample_depth -= 1
            if self.sample_depth: return
        self.output.append(f'</{tag}>')

    def handle_data(self, value):
        if not self.sample_depth: self.output.append(escape(translate(value), quote=False))

    def handle_entityref(self, name):
        if not self.sample_depth: self.output.append(f'&{name};')

    def handle_charref(self, name):
        if not self.sample_depth: self.output.append(f'&#{name};')
    def handle_decl(self, decl): self.output.append(f'<!{decl}>')
    def handle_comment(self, text): self.output.append(f'<!--{text}-->')

def main():
    versions = prepare_assets()
    (ROOT / 'en').mkdir(exist_ok=True)
    for name in ('index.html', 'privacy.html', 'copyright.html', 'third-party.html'):
        source = version_links((ROOT / name).read_text(encoding='utf-8'), versions)
        (ROOT / name).write_text(source, encoding='utf-8', newline='\n')
        page = EnglishPage(name)
        page.versions = versions
        page.feed(source)
        content = ''.join(page.output)
        (ROOT / 'en' / name).write_text(content, encoding='utf-8', newline='\n')
        print(f'Generated en/{name}')

if __name__ == '__main__': main()
