from . import ModelGroup, ModelComponent


class ColumnHeading(ModelGroup):
    @property
    def heading(self):
        return self.get('heading')
    
    @property
    def alignment(self):
        return self.get('alignment')

    @property
    def alternativeLabel(self):
        return self.get('alternativeLabel')


class ColumnLayout(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    @property
    def columnAlignment(self):
        return self.get('columnAlignment')
    @property
    def group(self):
        return self.get('group')


class ColumnAppearance(ModelGroup):
    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')

    @property
    def formatMask(self):
        return self.get('formatMask')

    @property
    def backgroundColor(self):
        return self.get('backgroundColor')

    @property
    def foregroundColor(self):
        return self.get('foregroundColor')

    @property
    def barWidth(self):
        return self.get('barWidth')

    @property
    def width(self):
        return self.get('width')

    @property
    def height(self):
        return self.get('height')

    @property
    def template(self):
        return self.get('template')

    @property
    def viewFileAs(self):
        return self.get('viewFileAs')

    @property
    def downloadText(self):
        return self.get('downloadText')

    @property
    def group(self):
        return self.get('group')


class ColumnSource(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def databaseColumn(self):
        return self.get('databaseColumn')
    
    @property
    def sqlExpression(self):
        return self.get('sqlExpression')
    
    @property
    def primaryKey(self):
        return self.get('primaryKey')

    @property
    def dataType(self):
        return self.get('dataType')

    @property
    def availableOnClient(self):
        return self.get('availableOnClient')

    @property
    def valueProtected(self):
        return self.get('valueProtected')

    @property
    def timezoneAware(self):
        return self.get('timezoneAware')


class ColumnSorting(ModelGroup):
    @property
    def defaultSequence(self):
        return self.get('defaultSequence')
    @property
    def direction(self):
        return self.get('direction')
    @property
    def sortable(self):
        return self.get('sortable')


class ColumnLink(ModelGroup):
    @property
    def target(self):
        return self.get('target')
    @property
    def linkText(self):
        return self.get('linkText')
    @property
    def linkAttributes(self):
        return self.get('linkAttributes')


class ColumnAdvanced(ModelGroup):
    @property
    def htmlDomId(self):
        return self.get('htmlDomId')
    
    @property
    def endUserAlias(self):
        return self.get('endUserAlias')

    @property
    def computeSum(self):
        return self.get('computeSum')
    
    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')
    
    @property
    def customAttributes(self):
        return self.get_as_list('customAttributes')
    
    @property
    def cellWidth(self):
        return self.get('cellWidth')
    

class ColumnExportPrinting(ModelGroup):
    @property
    def includeInExportPrint(self):
        return self.get('includeInExportPrint')
    
    @property
    def printWidth(self):
        return self.get('printWidth')


class ColumnColumnFilter(ModelGroup):
    @property
    def lovType(self):
        return self.get('lovType')
    
    @property
    def performanceImpactingOperators(self):
        return self.get('performanceImpactingOperators')
    
    
class ColumnLink(ModelGroup):
    @property
    def target(self):
        return self.get('target')
    
    @property
    def linkText(self):
        return self.get('linkText')
    
    @property
    def linkAttributes(self):
        return self.get_as_list('linkAttributes')
    

class ColumnColumnFormatting(ModelGroup):
    @property
    def htmlExpression(self):
        return self.get('htmlExpression')
    

class ColumnSecurity(ModelGroup):
    @property
    def authorizationScheme(self):
        return self.get('authorizationScheme')
    
    @property
    def escapeSpecialChars(self):
        return self.get('escapeSpecialChars')


class ColumnValidation(ModelGroup):
    @property
    def valueRequired(self):
        return self.get('valueRequired')
    
    @property
    def maxLength(self):
        return self.get('maxLength')
    

class ColumnGenAI(ModelGroup):
    @property
    def columnContext(self):
        return self.get('columnContext')
    
    @property
    def referenceDataType(self):
        return self.get('referenceDataType')
    
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')
    
class ColumnEnableUsersTo(ModelGroup):
    @property
    def pivot(self):
        return self.get('pivot')
    

class Column(ModelComponent):
    
    # Properties

    @property
    def columnName(self):
        return self.get('columnName')

    @property
    def name(self):
        return self.get('name')

    @property
    def type(self):
        return self.get('type')

    @property
    def reportColumnQueryId(self):
        return self.get('reportColumnQueryId')

    @property
    def derivedColumn(self):
        return self.get('derivedColumn')
    
    # Groups

    @property
    def heading(self) -> ColumnHeading:
        return self.groups.get('heading', None)

    @property
    def layout(self) -> ColumnLayout:
        return self.groups.get('layout', None)

    @property
    def appearance(self) -> ColumnAppearance:
        return self.groups.get('appearance', None)

    @property
    def source(self) -> ColumnSource:
        return self.groups.get('source', None)

    @property
    def sorting(self) -> ColumnSorting:
        return self.groups.get('sorting', None)

    @property
    def link(self) -> ColumnLink:
        return self.groups.get('link', None)

    @property
    def advanced(self) -> ColumnAdvanced:
        return self.groups.get('advanced', None)
    
    @property
    def link(self) -> ColumnLink:
        return self.groups.get('link', None)
    
    @property
    def columnFormatting(self) -> ColumnColumnFormatting:
        return self.groups.get('columnFormatting', None)

    @property
    def columnFilter(self) -> ColumnColumnFilter:
        return self.groups.get('columnFilter', None)
    
    @property
    def security(self) -> ColumnSecurity:
        return self.groups.get('security', None)
    
    @property
    def exportPrinting(self) -> ColumnExportPrinting:
        return self.groups.get('exportPrinting', None)
    
    @property
    def validation(self) -> ColumnValidation:
        return self.groups.get('validation', None)
    
    @property
    def genAI(self) -> ColumnGenAI:
        return self.groups.get('genAI', None)
    
    @property
    def enableUsersTo(self) -> ColumnEnableUsersTo:
        return self.groups.get('enableUsersTo', None)
    

    # Child
