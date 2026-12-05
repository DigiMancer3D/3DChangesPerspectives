"""Pure source-line interpolation for the editor-led linked viewport."""
from bisect import bisect_right


def monotonic_positions(points):
    """Use first rendered location for duplicate source lines; never go backward."""
    unique = {}
    for line, y in points:
        unique[line] = min(y, unique.get(line, y))
    result = []
    last = 0.0
    for line, y in sorted(unique.items()):
        last = max(last, y)
        result.append((float(line), float(last)))
    return result


def interpolate_y(points, source_position):
    if not points:
        return 0.0
    index = bisect_right(points, (float(source_position), float('inf'))) - 1
    if index < 0:
        return points[0][1]
    if index >= len(points) - 1:
        return points[-1][1]
    line0, y0 = points[index]
    line1, y1 = points[index + 1]
    return y0 + (y1 - y0) * (source_position - line0) / (line1 - line0)


def linked_target(points, source_position, editor_value, editor_min, editor_max, reader_min, reader_max, line_count):
    # Scrollbars end at the *last viewport*, not the final source line.
    # Snap endpoints explicitly so an expanded reader never has an unreachable tail.
    if editor_value <= editor_min:
        return reader_min
    if editor_value >= editor_max:
        return reader_max
    y = interpolate_y(points, source_position) if points else (
        reader_min + (reader_max - reader_min) * (source_position - 1) / max(1, line_count - 1))
    return round(max(reader_min, min(reader_max, y)))
