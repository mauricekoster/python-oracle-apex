from apexparser import *


def test_button_0(apex_parser):
    b: Button = apex_parser.parse(
"""button A (
    )
""")

    assert isinstance(b, Button)


def test_button_advanced(apex_parser):
    b: Button = apex_parser.parse(
"""button A (
        advanced {
            customAttributes: style="text-align: center;"
        }
    )
""")

    assert isinstance(b, Button)



def test_button_behavior(apex_parser):
    b: Button = apex_parser.parse(
"""button A (
    behavior {
        action: redirectThisApp
        warnOnUnsavedChanges: doNotCheck
        databaseAction: insert
        targetUrl: javascript:apex.confirm(htmldb_delete_message,'DELETE');
        executeValidations: false
        requiresConfirmation: true
        target: {
            page: 1
            clearCache: [ 
                6 
                XX
                AA
                RIR 
            ]
        }
    }
    )
""")

    assert isinstance(b, Button)
    assert b.behavior.action == 'redirectThisApp'
    assert b.behavior.warnOnUnsavedChanges == 'doNotCheck'
    assert b.behavior.databaseAction == 'insert'
    assert b.behavior.target['page'] == 1
    assert b.behavior.targetUrl == "javascript:apex.confirm(htmldb_delete_message,'DELETE');"
    assert b.behavior.executeValidations == False
    assert b.behavior.requiresConfirmation == True


def test_button_confirmation(apex_parser):
    b: Button = apex_parser.parse(
"""button A (
        confirmation {
            message: Please confirm you wish to remove all existing transaction history
            style: information
        }
    )
""")

    assert isinstance(b, Button)
    assert b.confirmation.message == 'Please confirm you wish to remove all existing transaction history'
    assert b.confirmation.style == 'information'



def test_button_layout(apex_parser):
    b: Button = apex_parser.parse(
"""button A (
        layout {
            sequence: 60
            region: @contrib-filters
            slot: regionBody
            columnCssClasses: xtCenter
        }
    )
""")

    assert isinstance(b, Button)
    assert b.layout.sequence == 60



def test_button_security(apex_parser):
    b: Button = apex_parser.parse(
"""button A (
        security {
            authorizationScheme: @contribution-rights
        }
    )
""")

    assert isinstance(b, Button)
    assert b.security.authorizationScheme == '@contribution-rights'

        

def test_button_server_side_condition(apex_parser):
    b: Button = apex_parser.parse(
"""button A (
        serverSideCondition {
            type: itemIsNull
            item: P7_ID
        }
    )
""")

    assert isinstance(b, Button)
    assert b.serverSideCondition.type == 'itemIsNull'
    assert b.serverSideCondition.item == 'P7_ID'

        