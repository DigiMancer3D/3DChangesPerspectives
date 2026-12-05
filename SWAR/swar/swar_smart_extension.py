"""Additive SWAR .script reader data, source-rail and typography helpers.

No third-party dependencies. Does not modify private script files on disk.
"""
from __future__ import annotations

import re
from html import unescape
from .markdown_links import iter_markdown_urls, normalized_web_url

_HEADER_END = re.compile(r'^!{5,}.*\bat ending song\b.*!{5,}$', re.I)
_SECTION = re.compile(r'^:[^:\n]+:$')
_FENCED_STORAGE = re.compile(r'^```storage[ \t]*$', re.M)
_SECRET = re.compile(r'^([^:\n]+):[ \t]+(.*)$')
_RAIL = '================  ==================\n----------------  ------------------'
_SPACER = '######         >> .. <<'


def extend_private_blocks(doc, source_text: str):
    """Reclassify uppercase KEY: value lines only in approved private scopes.

    Called after normal parsing, so existing SWAR sections, .arcs and Markdown
    parsing remain untouched. In particular fenced content is never scanned.
    """
    if str(getattr(doc, 'path', '')).lower().endswith('.arcs'):
        return doc
    source_lines = source_text.splitlines()
    end = next((i for i, line in enumerate(source_lines, 1)
                if _HEADER_END.fullmatch(line.strip())), 0)
    active_section = False
    for block in doc.blocks:
        line_no = int(block.line_start)
        if end and line_no <= end:
            block.attrs['swar_top_header'] = True
        if block.kind in {'blank', 'markdown_paragraph_gap'}:
            continue
        if block.kind == 'markdown_fenced_box':
            # The storage fence is plain text and never belongs to the outer
            # :SECTION: region. It also never gets new secrets inside it.
            active_section = False
            continue
        if block.line_start != block.line_end or not (1 <= line_no <= len(source_lines)):
            active_section = False
            continue
        raw = source_lines[line_no - 1].strip()
        if _SECTION.fullmatch(raw):
            active_section = True
            continue
        match = _SECRET.fullmatch(raw)
        # Dynamic labels must be uppercase, including alphabetic characters;
        # spaces, digits, emoji and other symbols are valid in their labels.
        private_scope = (bool(end) and line_no <= end) or active_section
        is_upper_label = bool(match) and bool(re.search(r'[A-Z0-9]', match.group(1))) and \
            match.group(1) == match.group(1).upper()
        if private_scope and is_upper_label and block.kind != 'meta_secret':
            block.kind = 'meta_secret'
            block.text = match.group(2)
            block.attrs.update(key=match.group(1).strip(), masked=True)
            continue
        if block.kind != 'meta_secret':
            active_section = False
    setattr(doc, '_swar_header_end_line', end)
    return doc


def make_storage_footer(links: list[str]) -> str:
    links = list(links) or ['link.here']
    storage = ''
    for link in links:
        storage += '- ' + link + '\n' * 6 + _RAIL + '\n' * 6
    return ('\n' * 3 + '---' + '\n' * 3 + '---' + '\n' * 3 +
            '```storage\n\n' + storage + '```' +
            '\n' * 6 + ('\n' * 6).join([_SPACER] * 3) + '\n' * 6)


def append_storage_footer(text: str, links: list[str]) -> tuple[str, bool]:
    """Add only missing sources to a closed storage fence; preserve its notes."""
    from .parser import _extract_trailing_color_profile
    opening = None
    fence = None
    offset = 0
    existing = set()
    for line in text.splitlines(keepends=True):
        cleaned, _, _ = _extract_trailing_color_profile(line.rstrip('\r\n'))
        marker = re.fullmatch(r'[ \t]*(`{3,})([A-Za-z0-9_.+#-]*)[ \t]*', cleaned)
        if marker:
            if fence is None:
                fence = marker.group(1)
                if marker.group(2).lower() == 'storage':
                    opening = offset
            elif not marker.group(2) and len(marker.group(1)) >= len(fence):
                if opening is not None:
                    missing = list(dict.fromkeys(url for url in links if url not in existing))
                    if not missing:
                        return text, False
                    extra = ''.join('- ' + url + '\n' * 6 + _RAIL + '\n' * 6 for url in missing)
                    return text[:offset] + extra + text[offset:], True
                fence = None
        elif opening is not None:
            candidate = re.fullmatch(r'\s*-\s+((?:https?://|www\.)\S+)\s*', line, re.I)
            if candidate:
                url = normalized_web_url(candidate.group(1))
                if url:
                    existing.add(url)
            existing.update(iter_markdown_urls(line))
        offset += len(line)
    if fence is not None:
        return text, False  # don't insert into an unclosed author box
    return text.rstrip('\n') + make_storage_footer(links), True


def _scaled_inline(html: str, scale: float) -> str:
    return re.sub(r'(?i)(font-size:\s*)(\d+(?:\.\d+)?)px',
                  lambda m: m.group(1) + f'{float(m.group(2))*scale:.2f}px', html)


def scale_nonheader_html(html: str, doc, scale: float) -> str:
    """Reader body typography only. Header, links and copy hrefs unchanged."""
    if abs(float(scale) - 1) < 0.001:
        return html
    scale = min(2.5, max(0.65, float(scale)))
    endline = int(getattr(doc, '_swar_header_end_line', 0))
    if endline:
        # New SWAR versions have source-line anchors. These are also used by
        # linked scrolling, so they must stay unmodified and in source order.
        after = next((m.start() for m in re.finditer(
            r'<a\s+name="swar-line-(\d+)"[^>]*>', html)
            if int(m.group(1)) > endline), None)
        if after is None:
            # Older versions do not emit line anchors. Start after the header's
            # ending-song warning block, rather than resizing the whole page.
            warning = re.search(r'<div\s+class="bang-notice"[^>]*>[^<]*at ending song[^<]*</div>', html, re.I)
            after = warning.end() if warning else None
    else:
        after = html.find('<body>')
        if after >= 0:
            after += len('<body>')
        else:
            after = None
    if after is None or after < 0:
        return html
    close = html.rfind('</body>')
    if close < after:
        return html
    head = html[:after]
    body = html[after:close]
    tail = html[close:]
    # Add size overrides *only* for the body wrapper. Header CSS remains original.
    overrides = []
    style = head.split('<style>', 1)[-1].split('</style>', 1)[0]
    for rule in re.finditer(r'([^{}]+)\{([^{}]+)\}', style):
        size = re.search(r'font-size:\s*(\d+(?:\.\d+)?)px', rule.group(2), re.I)
        if size is None:
            continue
        selectors = []
        for selector in rule.group(1).split(','):
            selector = selector.strip()
            if not selector or selector == 'body' or selector.startswith('@'):
                continue
            selectors.append('.swar-reader-body ' + selector)
        if selectors:
            overrides.append(', '.join(selectors) + ' { font-size:' +
                             f'{float(size.group(1))*scale:.2f}px;' + ' }')
    if overrides:
        css = '\n' + '\n'.join(overrides) + '\n'
        head = head.replace('</style>', css + '</style>', 1)
    # Inline size rules on the body blocks are also scaled. Original header
    # markup is outside this region, so it remains fixed.
    body = _scaled_inline(body, scale)
    return (head + f'<div class="swar-reader-body" style="font-size:{18*scale:.2f}px">' +
            body + '</div>' + tail)
