from . import ModelGroup, ModelComponent


class ActionAffectedElements(ModelGroup):
    @property
    def selectionType(self):
        return self.get('selectionType')
    @property
    def region(self):
        return self.get('region')
    @property
    def columns(self):
        return self.get_as_list('columns')
    @property
    def button(self):
        return self.get('button')
    @property
    def items(self):
        return self.get_as_list('items')
    
    @property
    def domObject(self):
        return self.get('domObject')
    @property
    def jquerySelector(self):
        return self.get('jquerySelector')
    @property
    def javaScriptExpression(self):
        return self.get('javaScriptExpression')
    

class ActionExecution(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    @property
    def fireWhenEventResultIs(self):
        return self.get('fireWhenEventResultIs')
    @property
    def fireOnInit(self):
        return self.get('fireOnInit')
    @property
    def stopExecutionOnError(self):
        return self.get('stopExecutionOnError')
    @property
    def waitForResult(self):
        return self.get('waitForResult')


class ActionLayout(ModelGroup):
    @property
    def position(self):
        return self.get('position')

    @property
    def sequence(self):
        return self.get('sequence')

    
class ActionAppearance(ModelGroup):
    @property
    def icon(self):
        return self.get('icon')

    @property
    def hot(self):
        return self.get('hot')

    @property
    def displayType(self):
        return self.get('displayType')

    @property
    def showAsDisabled(self):
        return self.get('showAsDisabled')

    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')

    
class ActionBehavior(ModelGroup):
    @property
    def type(self):
        return self.get('type')

    @property
    def target(self) -> dict:
        return self.get('target')

    @property
    def targetUrl(self):
        return self.get('targetUrl')

    @property
    def linkAttributes(self):
        return self.get('linkAttributes')
    

class ActionSettings(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')
    @property
    def itemsToSubmit(self):
        return self.get_as_list('itemsToSubmit')
    @property
    def plsqlCode(self):
        return self.get('plsqlCode')
    
    @property
    def suppressChangeEvent(self):
        return self.get('suppressChangeEvent')

    @property
    def value(self):
        return self.get('value')
    

class Action(ModelComponent):

    # Properties

    @property
    def name(self):
        return self.get('name')
    @property
    def action(self):
        return self.get('action')
    @property
    def type(self):
        return self.get('type')
    @property
    def position(self):
        return self.get('position')
    @property
    def template(self):
        return self.get('template')
    @property
    def label(self):
        return self.get('label')

    # Groups

    @property
    def layout(self) -> ActionLayout:
        return self.groups.get('layout', None)
    @property
    def appearance(self) -> ActionAppearance:
        return self.groups.get('appearance', None)    
    @property
    def behavior(self) -> ActionBehavior:
        return self.groups.get('behavior', None)    
    @property
    def execution(self) -> ActionExecution:
        return self.groups.get('execution', None)    
    @property
    def affectedElements(self) -> ActionAffectedElements:
        return self.groups.get('affectedElements', None)    
    @property
    def settings(self) -> ActionSettings:
        return self.groups.get('settings', None)    