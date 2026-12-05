from __future__ import annotations
import os
import pytest


def test_real_qt_split_anchors_and_endpoints(tmp_path, monkeypatch):
    monkeypatch.setenv('QT_QPA_PLATFORM', os.environ.get('QT_QPA_PLATFORM', 'offscreen'))
    pytest.importorskip('PySide6')
    from PySide6.QtWidgets import QApplication
    from PySide6.QtTest import QTest
    from swar.gui_shell import SwarShellWindow
    from swar.scroll_map import linked_target

    app = QApplication.instance() or QApplication([])
    sample = tmp_path / 'scroll.script'
    table = '| Name | URL |\n|---|---|\n' + '\n'.join(
        f'| {"long text " * (i % 13 + 1)} | [ref](https://example.com/{i}) |' for i in range(100))
    sample.write_text('Title:: Scroll\n\n' + table + '\n\n```presentation\n[Notes]\n' + '\n'.join('Long note ' * (i % 7 + 1) for i in range(40)) + '\n```\n\n' + '\n'.join('End ' + str(i) for i in range(70)), encoding='utf-8')
    win = SwarShellWindow(str(sample), udata_path=str(tmp_path / 'SWAR.udata'))
    try:
        win.resize(1100, 680)
        win.show()
        tab = win.active_tab()
        tab.set_mode('split')
        win.toggle_linked_scrolling(True)
        QTest.qWait(160)
        assert len(tab._reader_line_positions) > 180, 'Qt did not retain per-row anchors'
        assert len({y for _, y in tab._reader_line_positions}) > 150, 'Qt collapsed distinct anchors'
        eb, rb = tab.editor.verticalScrollBar(), tab.reader.verticalScrollBar()
        assert eb.maximum() > 0 and rb.maximum() > 0
        for value in (0, 2700, 5000, 8200, 10000):
            tab.bottom_scroll.setValue(value)
            QTest.qWait(50)
            target = linked_target(tab._reader_line_positions, tab._editor_source_position(), eb.value(), eb.minimum(), eb.maximum(), rb.minimum(), rb.maximum(), tab.editor.blockCount())
            assert abs(rb.value() - target) <= 2
        assert eb.value() == eb.maximum() and rb.value() == rb.maximum()
        tab.bottom_scroll.setValue(0)
        assert eb.value() == eb.minimum() and rb.value() == rb.minimum()
        tab.bottom_scroll.setValue(4500)
        QTest.qWait(50)
        old_map = list(tab._reader_line_positions)
        tab.splitter.setSizes([700, 300])
        QTest.qWait(150)
        assert tab._reader_line_positions != old_map, 'resize did not rebuild anchor coordinates'
        tab.change_reader_font_scale(1)
        QTest.qWait(150)
        tab.bottom_scroll.setValue(10000)
        assert eb.value() == eb.maximum() and rb.value() == rb.maximum()
    finally:
        win.close()
        app.processEvents()
