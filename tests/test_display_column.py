from apexparser import *


def test_display_column_0(apex_parser):
    d = apex_parser.parse(
"""displayColumn A (
    )
""")

    assert isinstance(d, DisplayColumn)


def test_display_column_properties(apex_parser):
    d = apex_parser.parse(
"""displayColumn A (
        sequence: 10
    )
""")

    assert isinstance(d, DisplayColumn)
    assert d.sequence == 10


def test_display_column_identification(apex_parser):
    d = apex_parser.parse(
"""displayColumn A (
        sequence: 10
        identification {
            column: AAA
        }
    )
""")

    assert isinstance(d, DisplayColumn)
    assert d.sequence == 10
    assert d.identification.column == 'AAA'

def test_display_layout(apex_parser):
    d = apex_parser.parse(
"""displayColumn A (
        layout {
            show: true
            frozen: true
            width: 10
            sequence: 20
        }
    )
""")

    assert isinstance(d, DisplayColumn)
    assert d.layout.sequence == 20
    assert d.layout.show == True
    assert d.layout.frozen == True
    assert d.layout.width == 10