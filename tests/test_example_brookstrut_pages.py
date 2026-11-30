from apexparser import *


def test_page_p00001(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00001-home.apx")
    assert p.name == "Home"

def test_page_p00002(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00002-sales-history-content-row.apx")
    assert p.name == "Sales History Content Row"

def test_page_p00003(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00003-store-performance.apx")
    assert p.name == "Store"

def test_page_p00004(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00004-settings.apx")
    assert p.name == "Administration"

def test_page_p00005(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00005-sales.apx")
    assert p.name == "Sales"

def test_page_p00006(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00006-stores-report-content-row.apx")
    assert p.name == "Stores Report  - Content Row"

def test_page_p00007(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00007-store.apx")
    assert p.name == "Store"

def test_page_p00008(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00008-store-regions.apx")
    assert p.name == "Store Regions"

def test_page_p00009(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00009-region.apx")
    assert p.name == "Region"

def test_page_p00011(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00011-products.apx")
    assert p.name == "Products"

def test_page_p00012(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00012-product.apx")
    assert p.name == "Product"

def test_page_p00013(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00013-sales-history-classic.apx")
    assert p.name == "Sales History Classic"

def test_page_p00014(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00014-about.apx")
    assert p.name == "About"

def test_page_p00015(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00015-region-stores.apx")
    assert p.name == "Region Stores"

def test_page_p00016(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00016-top-users.apx")
    assert p.name == "Top Users"

def test_page_p00017(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00017-activity-calendar.apx")
    assert p.name == "Activity Calendar"

def test_page_p00018(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00018-sales-by-product.apx")
    assert p.name == "Sales by Product"

def test_page_p00019(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00019-reports.apx")
    assert p.name == "Reports"

def test_page_p00020(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00020-sales-by-store-by-day.apx")
    assert p.name == "Sales by Store by Day"

def test_page_p00021(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00021-event-log.apx")
    assert p.name == "Event Log"

def test_page_p00022(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00022-sales-by-store-by-week.apx")
    assert p.name == "Sales by Store by Week"

def test_page_p00023(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00023-sales-history-interactive-grid.apx")
    assert p.name == "Sales History Interactive Grid"

def test_page_p00024(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00024-sales-history-generation-log.apx")
    assert p.name == "Sales History Generation Log"

def test_page_p00025(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00025-sales-by-product-and-store-by-week.apx")
    assert p.name == "Sales by Product and Store by Week"

def test_page_p00026(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00026-remove-transaction-history.apx")
    assert p.name == "Remove Transaction History"

def test_page_p00027(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00027-product-availability.apx")
    assert p.name == "Product Availability"

def test_page_p00028(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00028-generate-transactions.apx")
    assert p.name == "Generate Transactions"

def test_page_p00029(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00029-generate-transaction.apx")
    assert p.name == "Generate Transaction"

def test_page_p00030(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00030-transaction.apx")
    assert p.name == "Transaction"


def test_page_p00031(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00031-transactions-generated.apx")
    assert p.name == "100 Transactions Generated"


def test_page_p00032(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00032-table-counts.apx")
    assert p.name == "Table Counts"


def test_page_p00033(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00033-transaction-log.apx")
    assert p.name == "Transaction Log"


def test_page_p00034(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00034-transaction-summary-by-minute.apx")
    assert p.name == "Transaction Summary by Minute"


def test_page_p00035(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00035-transaction-summary-by-hour.apx")
    assert p.name == "Transaction Summary by Hour"


def test_page_p00036(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00036-transaction-detail.apx")
    assert p.name == "Transaction Detail"


def test_page_p00038(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00038-sales-history-content-row-with-menu.apx")
    assert p.name == "Sales History Content Row with Menu"


def test_page_p00039(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00039-page-views.apx")
    assert p.name == "Page Views"


def test_page_p00040(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00040-reset-sample-data.apx")
    assert p.name == "Reset Sample Data"

def test_page_p00041(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00041-load-data.apx")
    assert p.name == "Load Data"

def test_page_p00042(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00042-sales-history-calendar.apx")
    assert p.name == "Sales History Calendar"

def test_page_p00043(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00043-recent-sales.apx")
    assert p.name == "Recent Sales"

def test_page_p00045(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00045-sales-history-smart-search-w-menu-actions.apx")
    assert p.name == "Sales History Smart Search w Menu Actions"

def test_page_p00046(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00046-sales-history-cards.apx")
    assert p.name == "Sales History Cards"

def test_page_p00050(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00050-sales-history-classic1.apx")
    assert p.name == "Sales History Classic"

def test_page_p00051(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00051-sales-history-classic-ir.apx")
    assert p.name == "Sales History Interactive Report"


def test_page_p00101(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p00101-login.apx")
    assert p.name == "Login"

def test_page_p10010(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p10010-theme-style-selection.apx")
    assert p.name == "Theme Style Selection"

def test_page_p10020(apex_parser):
    p = apex_parser.parse_file("examples/brookstrut/pages/p10020-configuration-options.apx")
    assert p.name == "Configuration Options"    