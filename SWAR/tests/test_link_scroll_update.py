from __future__ import annotations

from pathlib import Path
import re
from urllib.parse import unquote

import pytest

from swar.parser import SwarParser
from swar.renderer_html import render_doc_html
from swar.outline import outline_text
from swar.swar_smart_extension import append_storage_footer, scale_nonheader_html
from swar.scroll_map import monotonic_positions, interpolate_y, linked_target


SAMPLE = r'''SWAR:: Link & Scroll test
URL: https://private.example/key
TEXT: [hidden](https://private.example/header)
!!!!!!!!!!!!!!!!! NOTHING at ending song !!!!!!!!!!!!!!!!!

- https://example.com/standalone
- www.example.com/legacy
! https://private.example/bang !

See [one](https://example.com/One?x=1&y=2) and **[two](https://example.com/Two_(Test))**.
- [list](https://example.com/List)
- [ ] task [check](https://example.com/Check)
> quoted [reference](https://example.com/Quote)
>> arrow [Mixed case](https://example.com/Case_(Sensitive)) <<

| Heading | Sources |
|---|---|
| A | [table 1](https://example.com/Table1) and [table 2](<https://example.com/Table2> "Title") |
| B | [a \| b](https://example.com/Table3) |
| C | https://example.com/TableRaw |

```presentation
[Window]
[panel](https://example.com/Panel)
- https://example.com/PanelRaw
```

>>!!
[first](https://example.com/Important)
!! !! !!<<

Autolink <https://example.com/Auto>.
`[code](https://private.example/code)`
``[code](https://private.example/double-code)``
\[literal](https://private.example/escaped)
- ../private/local.pdf
'''
EXPECTED = ['https://example.com/standalone', 'https://www.example.com/legacy'] + [
    'https://example.com/' + x for x in [
        'One?x=1&y=2', 'Two_(Test)', 'List', 'Check', 'Quote', 'Case_(Sensitive)',
        'Table1', 'Table2', 'Table3', 'TableRaw', 'Panel', 'PanelRaw', 'Important', 'Auto']]


def test_outline_links_and_copy_targets():
    doc = SwarParser().parse(SAMPLE, path='test.script')
    assert doc.source_links == EXPECTED
    output = outline_text(doc)
    assert all(link in output for link in EXPECTED)
    assert 'private.example' not in output
    assert '../private/' not in output
    html = render_doc_html(doc)
    urls = [unquote(x) for x in re.findall(r'class="inline-copy-link" href="copy:([^"]+)"', html)]
    assert urls == EXPECTED[2:]
    assert 'https://private.example/code' not in urls
    assert any(b.kind == 'markdown_dash_item' and '[list]' in b.text for b in doc.blocks)


def test_storage_fill_preserves_author_notes_and_is_idempotent():
    initial, changed = append_storage_footer(SAMPLE, EXPECTED[:2])
    assert changed
    initial = initial.replace('- ' + EXPECTED[0], '- ' + EXPECTED[0] + '\nMy handwritten note 🌟')
    new, changed = append_storage_footer(initial, EXPECTED)
    assert changed
    assert 'My handwritten note 🌟' in new
    assert all(new.count('- ' + url + '\n') >= 1 for url in EXPECTED)
    assert append_storage_footer(new, EXPECTED) == (new, False)
    assert SwarParser().parse(new).source_links == EXPECTED  # no feedback loop from footer
    unclosed = 'Title\n```storage\n- https://example.com/old\n'
    assert append_storage_footer(unclosed, EXPECTED) == (unclosed, False)


def test_source_line_anchors_in_multiline_blocks():
    doc = SwarParser().parse(SAMPLE)
    html = render_doc_html(doc)
    anchors = [int(n) for n in re.findall(r'name="swar-line-(\d+)"', html)]
    assert anchors == sorted(anchors)
    table = next(b for b in doc.blocks if b.kind == 'markdown_table')
    for line in range(table.line_start + 2, table.line_end + 1):
        assert line in anchors
        assert re.search(r'<td[^>]*><a name="swar-line-' + str(line) + '"', html)
    fence = next(b for b in doc.blocks if b.kind == 'markdown_fenced_box')
    assert fence.attrs['body_source_lines'] == [fence.line_start + 2, fence.line_start + 3]
    assert all(n in anchors for n in fence.attrs['body_source_lines'])
    important = next(b for b in doc.blocks if b.kind == 'important')
    assert all(n in anchors for n in important.attrs['body_source_lines'])
    scaled = scale_nonheader_html(html, doc, 1.8)
    assert re.findall(r'name="swar-line-(\d+)"', scaled) == [str(x) for x in anchors]


def test_large_uneven_table_and_source_order():
    table = '| Item | Source |\n|---|---|\n' + '\n'.join(
        f'| {"very long description " * (1 + i % 15)} | [source {i}](https://example.com/{i}) |' for i in range(240))
    doc = SwarParser().parse(table)
    assert doc.source_links == [f'https://example.com/{i}' for i in range(240)]
    html = render_doc_html(doc)
    assert html.count('class="inline-copy-link"') == 240
    assert all(f'name="swar-line-{i}"' in html for i in range(3, 243))


def test_scroll_mapping_and_real_endpoints():
    points = monotonic_positions([(1, 4), (2, 20), (3, 750), (4, 760), (5, 1250), (6, 1800), (6, 1810), (7, 1700)])
    assert points[-1] == (7, 1800)
    assert interpolate_y(points, 2.5) == 385
    args = (0, 5, 0, 1700, 7)
    assert linked_target(points, 1, 0, *args) == 0
    assert linked_target(points, 3, 2, *args) == 750
    assert linked_target(points, 4, 5, *args) == 1700
    assert linked_target(points, 99, 4, *args) == 1700
    assert linked_target([], 4, 2, *args) == 850


def test_archive_flow_example_renders():
    sample = Path(__file__).resolve().parents[1] / 'LAP201_show_Flow.script'
    if not sample.exists():
        pytest.skip('Private archive sample is not distributed with the update')
    doc = SwarParser().parse_file(sample)
    html = render_doc_html(doc)
    assert html.count('swar-line-') >= len(doc.blocks)
