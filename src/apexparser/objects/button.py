from . import ApexGroup, ApexObject


class ButtonLayout(ApexGroup):
    def __init__(self, initial_data={}):
        super().__init__(initial_data)

    @property
    def sequence(self):
        return self.properties.get('sequence', None)

    @property
    def region(self):
        return self.properties.get('region', None)


class ButtonAppearance(ApexGroup):
    def __init__(self, initial_data={}):
        super().__init__(initial_data)

class ButtonBehavior(ApexGroup):
    @property
    def target(self):
        return self.properties.get('target', None)

    @property
    def action(self):
        return self.properties.get('action', None)
    
    @property
    def warnOnUnsavedChanges(self):
        return self.properties.get('warnOnUnsavedChanges', None)
    
    @property
    def databaseAction(self):
        return self.properties.get('databaseAction', None)
    
    @property
    def targetUrl(self):
        return self.properties.get('targetUrl', None)
    
    @property
    def executeValidations(self):
        return self.properties.get('executeValidations', None)

    @property
    def requiresConfirmation(self):
        return self.properties.get('requiresConfirmation', None)
    
    
    
class ButtonServerSideCondition(ApexGroup):
    @property
    def type(self):
        return self.properties.get('type', None)
    
    @property
    def item(self):
        return self.properties.get('item', None)
    

class ButtonConfirmation(ApexGroup):
    @property
    def message(self):
        return self.properties.get('message', None)
    
    @property
    def style(self):
        return self.properties.get('style', None)


class ButtonSecurity(ApexGroup):
    @property
    def authorizationScheme(self):
        return self.properties.get('authorizationScheme', None)
    

class ButtonAdvanced(ApexGroup):
    pass
    
class Button(ApexObject):
    def __init__(self, component_id=None, initial_data={}):
        super().__init__(component_id, initial_data)

    @property
    def button_name(self):
        return self.properties.get('buttonName', None)

    @property
    def label(self):
        return self.properties.get('label', None)

    @property
    def appearance(self) -> ButtonAppearance:
        return self.groups.get('appearance', ButtonAppearance())

    @property
    def layout(self) -> ButtonLayout:
        return self.groups.get('layout', ButtonLayout())

    @property
    def behavior(self) -> ButtonBehavior:
        return self.groups.get('behavior', ButtonBehavior())

    @property
    def serverSideCondition(self) -> ButtonServerSideCondition:
        return self.groups.get('serverSideCondition', None)
    
    @property
    def confirmation(self) -> ButtonConfirmation:
        return self.groups.get('confirmation', None)
    
    @property
    def security(self) -> ButtonSecurity:
        return self.groups.get('security', None)

    @property
    def advanced(self) -> ButtonAdvanced:
        return self.groups.get('advanced', None)
    