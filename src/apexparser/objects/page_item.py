from . import ModelGroup, ModelComponent


class PageItemLabel(ModelGroup):
    @property
    def label(self):
        return self.get('label') 
    
    @property
    def alignment(self):
        return self.get('alignment') 


class PageItemSettings(ModelGroup):
    @property
    def trimSpaces(self):
        return self.get('trimSpaces')
    
    @property
    def showControls(self):
        return self.get('showControls')
    
    @property
    def valueProtected(self):
        return self.get('valueProtected')
    
    @property
    def minValue(self):
        return self.get('minValue')
    
    @property
    def maxValue(self):
        return self.get('maxValue')
    
    @property
    def numberAlignment(self):
        return self.get('numberAlignment')
    
    @property
    def virtualKeyboard(self):
        return self.get('virtualKeyboard')
    
    @property
    def pageActionOnSelection(self):
        return self.get('pageActionOnSelection')
    
    @property
    def executeValidations(self):
        return self.get('executeValidations')
    
    
class PageItemLayout(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')

    @property
    def region(self):
        return self.get('region')

    @property
    def slot(self):
        return self.get('slot')

    @property
    def startNewRow(self):
        return self.get('startNewRow')

    @property
    def labelColumnSpan(self):
        return self.get('labelColumnSpan')
    

class PageItemSource(ModelGroup):    
    @property
    def type(self):
        return self.get('type')
    
    @property
    def databaseColumn(self):
        return self.get('databaseColumn')
    
    @property
    def used(self):
        return self.get('used')
    
    @property
    def plsqlFunctionBody(self):
        return self.get('plsqlFunctionBody')
    
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')
    
    @property
    def staticValue(self):
        return self.get('staticValue')
    

class PageItemAppearance(ModelGroup):
    @property
    def template(self):
        return self.get('template')

    @property
    def templateOptions(self):
        return self.get_as_list('templateOptions')

    @property
    def height(self):
        return self.get('height')

    @property
    def formatMask(self):
        return self.get('formatMask')
    
    @property
    def width(self):
        return self.get('width')
    

class PageItemValidation(ModelGroup):
    pass


class PageItemAdvanced(ModelGroup):
    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')
    

class PageItemSessionState(ModelGroup):
    pass

class PageItemSecurity(ModelGroup):
    pass

class PageItemLov(ModelGroup):
    @property
    def type(self):
        return self.get('type')

    @property
    def lov(self):
        return self.get('lov')

    @property
    def displayNullValue(self):
        return self.get('displayNullValue')

    @property
    def nullDisplayValue(self):
        return self.get('nullDisplayValue')
    
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')
    
    @property
    def displayExtraValues(self):
        return self.get('displayExtraValues')
    

class PageItemDefault(ModelGroup):
    @property
    def type(self):
        return self.get('type')

    @property
    def staticValue(self):
        return self.get('staticValue')
    
    @property
    def sqlQuerySingleValue(self):
        return self.get('sqlQuerySingleValue')
    

class PageItemServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')


class PageItemHelp(ModelGroup):
    @property
    def inlineHelpText(self):
        return self.get('inlineHelpText')
    
    @property
    def helpText(self):
        return self.get('helpText')


class PageItem(ModelComponent):
    def __str__(self):
        return f"PageItem({self.name}:{self.type})"
    def __repr__(self):
        return f"PageItem<{self.name}:{self.type}>"
    # Properties

    @property
    def name(self):
        return self.get('name', self.component_id)

    @property
    def type(self):
        return self.get('type')

    # Groups

    @property
    def layout(self) -> PageItemLayout:
        return self.groups.get('layout', None)

    @property
    def label(self) -> PageItemLabel:
        return self.groups.get('label', None)

    @property
    def lov(self) -> PageItemLov:
        return self.groups.get('lov', None)

    @property
    def appearance(self) -> PageItemAppearance:
        return self.groups.get('appearance', None)
    
    @property
    def default(self) -> PageItemDefault:
        return self.groups.get('default', None)

    @property
    def help(self) -> PageItemHelp:
        return self.groups.get('help', None)

    @property
    def source(self) -> PageItemSource:
        return self.groups.get('source', None)
    
    @property
    def advanced(self) -> PageItemAdvanced:
        return self.groups.get('advanced', None)
    
    @property
    def settings(self) -> PageItemSettings:
        return self.groups.get('settings', None)

    @property
    def serverSideCondition(self) -> PageItemServerSideCondition:
        return self.groups.get('serverSideCondition', None)
    
    
    