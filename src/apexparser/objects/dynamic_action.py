from . import ModelGroup, ModelComponent


class DynamicActionExecution(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')


class DynamicActionSecurity(ModelGroup):
    @property
    def authorizationScheme(self):
        return self.get('authorizationScheme')
    

class DynamicActionWhen(ModelGroup):
    @property
    def event(self):
        return self.get('event')
    
    @property
    def customEvent(self):
        return self.get('customEvent')
        
    @property
    def selectionType(self):
        return self.get('selectionType')

    @property
    def region(self):
        return self.get('region')
    
    @property
    def interactiveGrid(self):
        return self.get('interactiveGrid')
    
    @property
    def columns(self):
        return self.get('columns')
    
    @property
    def button(self):
        return self.get('button')
        
    @property
    def items(self):
        return self.get('items')

    @property
    def domObject(self):
        return self.get('domObject')
    
    @property
    def jquerySelector(self):
        return self.get('jquerySelector')
    
    @property
    def javaScriptExpression(self):
        return self.get('javaScriptExpression')
    

class DynamicActionClientSideCondition(ModelGroup):
    pass


class DynamicAction(ModelComponent):

    # Properties
    
    @property
    def name(self):
        return self.get('name')

    # Groups

    @property
    def execution(self) -> DynamicActionExecution:
        return self.groups.get('execution', None)

    @property
    def when(self) -> DynamicActionWhen:
        return self.groups.get('when', None)

    @property
    def security(self) -> DynamicActionSecurity:
        return self.groups.get('security', None)
    