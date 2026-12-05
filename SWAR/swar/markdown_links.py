"""Shared explicit Markdown web-link grammar for rendering and source export."""
from __future__ import annotations
import re
from html import unescape
from urllib.parse import urlsplit

# One line, nested bracket labels and balanced destination parentheses (up to
# two nested levels), optional CommonMark-style title and angle destination.
_SCHEME = r'(?:https?://|www\.)'
_ATOM = r'[^\s()<>]'
_PAREN = rf'\((?:{_ATOM}|\({_ATOM}*\))*\)'
_DEST = rf'{_SCHEME}(?:{_ATOM}|{_PAREN})+'
MARKDOWN_LINK_RE = re.compile(
    rf'(?<![\\!])\[(?P<label>(?:[^\[\]\n]|\[[^\]\n]*\])+)\]\('
    rf'[ \t]*(?:<(?P<angle>{_SCHEME}[^<>\s]+)>|(?P<url>{_DEST}))'
    r'''(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?[ \t]*\)''', re.I)
# HTML-escaped input is used by the reader, so handle entity delimiters there.
AUTOLINK_RE = re.compile(rf'(?<!\\)<(?P<url>{_SCHEME}[^<>\s]+)>', re.I)
HTML_MARKDOWN_LINK_RE = re.compile(
    MARKDOWN_LINK_RE.pattern.replace('<(?P<angle>', '&lt;(?P<angle>')
    .replace('[^<>\\s]+)>|', '[^<>\\s]+?)&gt;|')
    .replace('"[^"\\n]*"', '&quot;(?:(?!&quot;).)*&quot;')
    .replace("'[^'\\n]*'", '&#x27;(?:(?!&#x27;).)*&#x27;'), re.I)
HTML_AUTOLINK_RE = re.compile(rf'&lt;(?P<url>{_SCHEME}[^<>\s]+?)&gt;', re.I)

def normalized_web_url(value: str) -> str | None:
    value = unescape(value.strip())
    value = re.sub(r'\\([!"#$%&\'()*+,\-./:;<=>?@\[\]\\^_`{|}~])', r'\1', value)
    if value.lower().startswith('www.'):
        value = 'https://' + value
    if any(c.isspace() or ord(c) < 32 for c in value):
        return None
    try:
        parts = urlsplit(value)
        return value if parts.scheme.lower() in {'http', 'https'} and parts.hostname else None
    except ValueError:
        return None

def bare_web_url(text: str) -> str | None:
    value = text.strip()
    if re.fullmatch(r'(?:https?://|www\.)[^\s<>]+', value, re.I):
        return normalized_web_url(value)
    return None


def split_table_cells(line: str) -> list[str]:
    """SWAR's existing table delimiter rules: an escaped pipe stays in its cell."""
    line = line.strip()
    if line.startswith('|'):
        line = line[1:]
    if line.endswith('|') and not line.endswith('\\|'):
        line = line[:-1]
    return [cell.strip() for cell in re.split(r'(?<!\\)\|', line)]


def iter_markdown_urls(text: str):
    # Preserve offsets and prevent code samples / escaped opening delimiters
    # from becoming sources. Leave other escaped punctuation in destinations.
    protected = re.sub(r'(`+)[^\n]*?\1(?!`)|\\(?=[\[<])(?:\[|<)',
                       lambda m: ' ' * len(m.group()), text)
    matches = list(MARKDOWN_LINK_RE.finditer(protected))
    covered = [(m.start(), m.end()) for m in matches]
    matches += [m for m in AUTOLINK_RE.finditer(protected)
                if not any(a <= m.start() < b for a, b in covered)]
    for match in sorted(matches, key=lambda m: m.start()):
        groups = match.groupdict()
        raw = groups.get('angle') or groups.get('url') or ''
        url = normalized_web_url(raw)
        if url:
            yield url
