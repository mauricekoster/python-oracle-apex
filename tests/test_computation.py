from apexparser import *


def test_computation_0(apex_parser):
    c: Computation = apex_parser.parse(
"""computation A (
    )
""")

    assert isinstance(c, Computation)


def test_computation_properties(apex_parser):
    c: Computation = apex_parser.parse(
"""computation A (
        itemName: name
    )
""")

    assert isinstance(c, Computation)
    assert c.itemName == 'name'


def test_computation_execution(apex_parser):
    c: Computation = apex_parser.parse(
"""computation A (
        itemName: name

        execution {
            sequence: 10
            point: beforeHeader
        }
    )
""")

    assert isinstance(c, Computation)
    assert c.itemName == 'name'

    assert c.execution.sequence == 10
    assert c.execution.point == 'beforeHeader'


def test_computation_computation(apex_parser):
    c: Computation = apex_parser.parse(
"""computation A (
        itemName: name

        computation {
            sqlQuery:
                ```sql
                select * from DUAL
                ```
        }
    )
""")

# TODO:
# type
# staticValue
# computationProcessed
# language
# sqlExpression
# plsqlExpression
# javaScriptExpression
# plsqlFunctionBody
# javaScriptFunctionBody
# itemName
# preference


    assert isinstance(c, Computation)
    assert c.itemName == 'name'

    assert c.computation.sqlQuery == '```sql\nselect * from DUAL\n```'


def test_computation_security(apex_parser):
    c: Computation = apex_parser.parse(
"""computation A (
        itemName: name
        security {
            authorizationScheme: @contribution-rights
        }
    )
""")

    assert isinstance(c, Computation)
    assert c.itemName == 'name'
    assert c.security.authorizationScheme == '@contribution-rights'


def test_computation_server_side_condition(apex_parser):
    c: Computation = apex_parser.parse(
"""computation A (
        itemName: name
        serverSideCondition {
            type: itemIsNull
            item: P1_VIEW_SELECTOR
        }
    )
""")

    assert isinstance(c, Computation)
    assert c.itemName == 'name'
    assert c.serverSideCondition.type == 'itemIsNull'
    assert c.serverSideCondition.item == 'P1_VIEW_SELECTOR'

