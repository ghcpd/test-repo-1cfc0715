"""
Tests for SVG attribute handling across the dominate module hierarchy.

Verifies that SVG-specific attribute name transformations (e.g. stroke_width -> stroke-width)
work correctly when SVG tags are constructed via keyword arguments.
"""

from dominate.svg import circle, rect, svg, g, path, line
from dominate.tags import div
from dominate.document import document


def test_svg_dashed_attributes_via_kwargs():
    """
    SVG elements should convert underscore-separated attribute names
    to dash-separated names for known SVG presentation attributes
    (e.g. stroke_width -> stroke-width, fill_opacity -> fill-opacity).
    """
    c = circle(cx=50, cy=50, r=40, stroke_width=2)
    rendered = c.render(pretty=False)
    assert 'stroke-width="2"' in rendered, (
        f"Expected 'stroke-width' attribute but got: {rendered}"
    )
    assert 'stroke_width' not in rendered, (
        f"Underscore form should not appear in rendered output: {rendered}"
    )


def test_svg_multiple_dashed_attributes():
    """
    Multiple SVG-specific dashed attributes should all be properly
    transformed when passed as keyword arguments to SVG tag constructors.
    """
    r = rect(
        x=10, y=10, width=100, height=50,
        fill_opacity='0.5',
        stroke_dasharray='5,5',
        font_size='12px',
    )
    rendered = r.render(pretty=False)
    assert 'fill-opacity="0.5"' in rendered, (
        f"Expected 'fill-opacity' but got: {rendered}"
    )
    assert 'stroke-dasharray="5,5"' in rendered, (
        f"Expected 'stroke-dasharray' but got: {rendered}"
    )
    assert 'font-size="12px"' in rendered, (
        f"Expected 'font-size' but got: {rendered}"
    )


def test_svg_in_document_context():
    """
    SVG elements nested inside a full HTML document should still
    correctly render SVG-specific dashed attributes. This tests the
    cross-module interaction between document.py, tags.py, and svg.py.
    """
    doc = document(title='SVG Test')
    with doc:
        with div(id='chart'):
            with svg(width=200, height=200):
                circle(
                    cx=100, cy=100, r=50,
                    stroke_width=3,
                    fill_opacity='0.8',
                )
    rendered = doc.render(pretty=False)
    assert 'stroke-width="3"' in rendered, (
        f"Expected 'stroke-width' in document render but got: {rendered}"
    )
    assert 'fill-opacity="0.8"' in rendered, (
        f"Expected 'fill-opacity' in document render but got: {rendered}"
    )
    # HTML tags should still work normally
    assert 'id="chart"' in rendered
