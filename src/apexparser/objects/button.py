from . import ModelGroup, ModelComponent


class ButtonLayout(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')

    @property
    def region(self):
        return self.get('region')


class ButtonAppearance(ModelGroup):
    pass


class ButtonBehavior(ModelGroup):
    @property
    def target(self):
        return self.get('target')

    @property
    def action(self):
        return self.get('action')
    
    @property
    def warnOnUnsavedChanges(self):
        return self.get('warnOnUnsavedChanges')
    
    @property
    def databaseAction(self):
        return self.get('databaseAction')
    
    @property
    def targetUrl(self):
        return self.get('targetUrl')
    
    @property
    def executeValidations(self):
        return self.get('executeValidations')

    @property
    def requiresConfirmation(self):
        return self.get('requiresConfirmation')
    
    
class ButtonServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def item(self):
        return self.get('item')
    

class ButtonConfirmation(ModelGroup):
    @property
    def message(self):
        return self.get('message')
    
    @property
    def style(self):
        return self.get('style')


class ButtonSecurity(ModelGroup):
    @property
    def authorizationScheme(self):
        return self.get('authorizationScheme')
    

class ButtonAdvanced(ModelGroup):
    pass

    
class Button(ModelComponent):
    def __str__(self):
        return f"Button({self.label or self.buttonName})"
    def __repr__(self):
        return f"Button<{self.label or self.buttonName}>"
    # Properties

    @property
    def buttonName(self):
        return self.get('buttonName')

    @property
    def label(self):
        return self.get('label')

    # Groups

    @property
    def appearance(self) -> ButtonAppearance:
        return self.groups.get('appearance', None)

    @property
    def layout(self) -> ButtonLayout:
        return self.groups.get('layout', None)

    @property
    def behavior(self) -> ButtonBehavior:
        return self.groups.get('behavior', None)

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
    