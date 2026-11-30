from apexparser import *


def test_page_p00001(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00001-home-desktop.apx")
    assert p.name == "Home"
