from apexparser import *


def test_page_p00001(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00001-home-desktop.apx")
    assert p.name == "&APPLICATION_TITLE."


def test_page_p00002(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00002-build-options.apx")
    assert p.name == "Build Options"


def test_page_p00003(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00003-opt-out-confirm.apx")
    assert p.name == "Opt Out Confirm"


def test_page_p00004(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00004-settings.apx")
    assert p.name == "Administration"


def test_page_p00005(apex_parser):
    p = apex_parser.parse_file("examples/poll/pages/p00005-publish-poll.apx")
    assert p.name == "Publish Poll"
