from apexparser import *


def test_control_break_0(apex_parser):
    c = apex_parser.parse(
"""controlBreak A (
    )
""")

    assert isinstance(c, ControlBreak)


def test_control_break_properties(apex_parser):
    c = apex_parser.parse(
"""controlBreak A (
        column: title
    )
""")
    
    assert isinstance(c, ControlBreak)
    
    assert c.column == 'title'


def test_control_break_advanced(apex_parser):
    c = apex_parser.parse(
"""controlBreak A (
        advanced {
            enabled: true
        }
    )
""")
    
    assert isinstance(c, ControlBreak)
    
    assert c.advanced.enabled == True


def test_control_break_layout(apex_parser):
    c = apex_parser.parse(
"""controlBreak A (
        layout {
            sequence: 10
        }
    )
""")
    
    assert isinstance(c, ControlBreak)
    
    assert c.layout.sequence == 10
    

def test_control_break_sort(apex_parser):
    c = apex_parser.parse(
"""controlBreak A (
        sort {
            direction: asc
            nulls: last
        }
    )
""")
    
    assert isinstance(c, ControlBreak)
    
    assert c.sort.direction == 'asc'    
    assert c.sort.nulls == 'last'
