from apexparser import *


def test_page_p00001(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00001-home-desktop.apx")
    assert p.name == "&APPLICATION_TITLE."


def test_page_p00002(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00002-build-options.apx")
    assert p.name == "&APPLICATION_TITLE."
