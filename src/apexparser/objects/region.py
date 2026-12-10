from . import ModelGroup, ModelComponent, Column

class RegionLayout(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')

    @property
    def parentRegion(self):
        return self.get('parentRegion')

    @property
    def slot(self):
        return self.get('slot')

    @property
    def startNewRow(self):
        return self.get('startNewRow')
    

class RegionAppearance(ModelGroup):
    @property
    def template(self):
        return self.get('template')
    
    @property
    def templateOptions(self):
        return self.get_as_list('templateOptions')
    
    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')
    
    @property
    def icon(self):
        return self.get('icon')
    
    @property
    def renderComponents(self):
        return self.get('renderComponents')
    

class RegionGenAI(ModelGroup):
    @property
    def naturalLanguageSupport(self):
        return self.get('naturalLanguageSupport')
    
    
class RegionActionsMenu(ModelGroup):
    @property
    def savePublicReport(self):
        return self.get('savePublicReport')
    

class RegionDownload(ModelGroup):
    @property
    def formats(self):
        return self.get_as_list('formats')
    

class RegionTitle(ModelGroup):
    @property
    def title(self):
        return self.get('title')

    @property
    def advancedFormatting(self):
        return self.get('advancedFormatting')

    @property
    def column(self):
        return self.get('column')

    @property
    def htmlExpression(self):
        return self.get('htmlExpression')
    
    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')
    
    
class RegionSource(ModelGroup):
    @property
    def list(self):
        return self.get('list')
    
    @property
    def breadcrumb(self):
        return self.get('breadcrumb')
    
    @property
    def filteredRegion(self):
        return self.get('filteredRegion')
    
    @property
    def type(self):
        return self.get('type')
    
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')
    
    @property
    def plsqlFunctionBody(self):
        return self.get('plsqlFunctionBody')

    @property
    def location(self):
        return self.get('location')
    
    @property
    def htmlCode(self):
        return self.get('htmlCode')
    

class RegionAdvanced(ModelGroup):
    pass


class RegionComponentAppearance(ModelGroup):
    @property
    def display(self):
        return self.get('display')
    @property
    def layout(self):
        return self.get('layout')
    @property
    def gridColumns(self):
        return self.get('gridColumns')
    @property
    def listTemplate(self):
        return self.get('listTemplate')
    @property
    def breadcrumbTemplate(self):
        return self.get('breadcrumbTemplate')
    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')
    @property
    def templateOptions(self):
        return self.get_as_list('templateOptions')
    @property
    def templateType(self):
        return self.get('templateType')
    @property
    def template(self):
        return self.get('template')
    @property
    def customAttributes(self):
        return self.get('customAttributes')
    @property
    def showNullValuesAs(self):
        return self.get('showNullValuesAs')
    @property
    def selectFirstRow(self):
        return self.get('selectFirstRow')
    @property
    def fixedRowHeight(self):
        return self.get('fixedRowHeight')


class RegionImage(ModelGroup):
    pass

class RegionChart(ModelGroup):
    @property
    def type(self):
        return self.get('type')


class RegionChartLayout(ModelGroup):
    @property
    def maxWidth(self):
        return self.get('maxWidth')
    
    @property
    def height(self):
        return self.get('height')


class RegionLegend(ModelGroup):
    @property
    def show(self):
        return self.get('show')
    
    @property
    def title(self):
        return self.get('title')
    
    @property
    def selector(self):
        return self.get('selector')
    
    @property
    def cssClasses(self):
        return self.get_as_list('cssClasses')
    
    @property
    def fontColor(self):
        return self.get('fontColor')
    
    @property
    def position(self):
        return self.get('position')
    
    @property
    def hideAndShowBehavior(self):
        return self.get('hideAndShowBehavior')
    
    @property
    def fontFamily(self):
        return self.get('fontFamily')
    
    @property
    def fontStyle(self):
        return self.get('fontStyle')
    
    @property
    def fontSize(self):
        return self.get('fontSize')
        

class RegionSettings(ModelGroup):
    @property
    def timeAxisType(self):
        return self.get('timeAxisType')
    
    @property
    def zoomAndScroll(self):
        return self.get('zoomAndScroll')

    @property
    def overline(self):
        return self.get('overline')
        
    @property
    def outputAs(self):
        return self.get('outputAs')

    @property
    def displayColumn(self):
        return self.get('displayColumn')
    
    @property
    def startDateColumn(self):
        return self.get('startDateColumn')
    
    @property
    def additionalCalendarViews(self):
        return self.get('additionalCalendarViews')
    
    @property
    def maxEventsDay(self):
        return self.get('maxEventsDay')

    @property
    def export(self):
        return self.get('export')

    @property
    def supplementalInfo(self):
        return self.get('supplementalInfo')
    
    @property
    def viewEditLink(self):
        return self.get('viewEditLink')
    
    
class RegionPluginAvatar(ModelGroup):
    @property
    def icon(self):
        return self.get('icon')


class RegionPluginBadge(ModelGroup):
    @property
    def label(self):
        return self.get('label')
    @property
    def value(self):
        return self.get('value')
    @property
    def state(self):
        return self.get('state')
    @property
    def columnWidth(self):
        return self.get('columnWidth')


class RegionPagination(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def displayPosition(self):
        return self.get('displayPosition')
    
    @property
    def partialPageRefresh(self):
        return self.get('partialPageRefresh')
    
    @property
    def showTotalCount(self):
        return self.get('showTotalCount')
    
    @property
    def maxRowsToDisplay(self):
        return self.get('maxRowsToDisplay')
    
    @property
    def cardsPerPage(self):
        return self.get('cardsPerPage')
    
    @property
    def entitiesPerPage(self):
        return self.get('entitiesPerPage')

    @property
    def initialEntitiesCount(self):
        return self.get('initialEntitiesCount')
    

class RegionAccessibility(ModelGroup):
    @property
    def useLandmark(self):
        return self.get('useLandmark')
    @property
    def landmarkType(self):
        return self.get('landmarkType')
    @property
    def landmarkLabel(self):
        return self.get('landmarkLabel')


class RegionReportLayout(ModelGroup):
    @property
    def numberOfRowsType(self):
        return self.get('numberOfRowsType')
    @property
    def numberOfRows(self):
        return self.get('numberOfRows')
    @property
    def item(self):
        return self.get('item')


class RegionPerformance(ModelGroup):
    @property
    def maxRowsToProcess(self):
        return self.get('maxRowsToProcess')
    
    @property
    def lazyLoading(self):
        return self.get('lazyLoading')


class RegionMessages(ModelGroup):
    @property
    def whenNoDataFound(self):
        return self.get('whenNoDataFound')
    
    @property
    def whenMoreDataFound(self):
        return self.get('whenMoreDataFound')
    
    @property
    def noDataFoundIcon(self):
        return self.get('noDataFoundIcon')


class RegionComponentAdvanced(ModelGroup):
    @property
    def stripHtml(self):
        return self.get('stripHtml')
    @property
    def sortNulls(self):
        return self.get('sortNulls')
    @property
    def customSvgStyles(self):
        return self.get('customSvgStyles')
    @property
    def oracleTextIndexColumn(self):
        return self.get('oracleTextIndexColumn')
    @property
    def emailFromAddress(self):
        return self.get('emailFromAddress')
    @property
    def initJavaScriptFunction(self):
        return self.get('initJavaScriptFunction')
    @property
    def regionAlias(self):
        return self.get('regionAlias')
    @property
    def reportIdItem(self):
        return self.get('reportIdItem')
    @property
    def maxRowsPerPageInSelector(self):
        return self.get('maxRowsPerPageInSelector')


class RegionServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def language(self):
        return self.get('language')
    
    @property
    def sqlExpression(self):
        return self.get('sqlExpression')


class RegionEntityTitle(ModelGroup):
    @property
    def singular(self):
        return self.get('singular')
    
    @property
    def plural(self):
        return self.get('plural')
    

class RegionPage(ModelGroup):
    @property
    def borderWidth(self):
        return self.get('borderWidth')
    
    @property
    def borderColor(self):
        return self.get('borderColor')


class RegionPageHeader(ModelGroup):
    @property
    def pageHeaderText(self):
        return self.get('pageHeaderText')

    
class RegionSecurity(ModelGroup):
    @property
    def authorizationScheme(self):
        return self.get('authorizationScheme')
    
    @property
    def escapeSpecialChars(self):
        return self.get('escapeSpecialChars')


class RegionToolbar(ModelGroup):
    @property
    def controls(self):
        return self.get('controls')

    @property
    def show(self):
        return self.get('show')
    
    @property
    def addButtonLabel(self):
        return self.get('addButtonLabel')
    
    
class RegionHeading(ModelGroup):
    @property
    def fixedTo(self):
        return self.get('fixedTo')
    

class RegionConfig(ModelGroup):
    @property
    def buildOption(self):
        return self.get('buildOption')
    

class Region(ModelComponent):
    def __repr__(self):
        return f"Region<{self.name}:{self.type}:{self.appearance.template}>"
    
    # direct

    @property
    def name(self):
        return self.get('name')

    @property
    def title(self):
        return self.get('title')

    @property
    def type(self):
        return self.get('type')

    # group

    @property
    def layout(self) -> RegionLayout:
        return self.groups.get('layout', None)

    @property
    def appearance(self) -> RegionAppearance:
        return self.groups.get('appearance', None)

    @property
    def settings(self) -> RegionSettings:
        return self.groups.get('settings', None)

    @property
    def plugin_avatar(self) -> RegionPluginAvatar:
        return self.groups.get('plugin-avatar', None)

    @property
    def plugin_badge(self) -> RegionPluginBadge:
        return self.groups.get('plugin-badge', None)

    @property
    def source(self) -> RegionSource:
        return self.groups.get('source', None)

    @property
    def pagination(self) -> RegionPagination:
        return self.groups.get('pagination', None)

    @property
    def accessibility(self) -> RegionAccessibility:
        return self.groups.get('accessibility', None)

    @property
    def reportLayout(self) -> RegionReportLayout:
        return self.groups.get('reportLayout', None)

    @property
    def performance(self) -> RegionPerformance:
        return self.groups.get('performance', None)

    @property
    def messages(self) -> RegionMessages:
        return self.groups.get('messages', None)

    @property
    def componentAppearance(self) -> RegionComponentAppearance:
        return self.groups.get('componentAppearance', None)

    @property
    def componentAdvanced(self) -> RegionComponentAdvanced:
        return self.groups.get('componentAdvanced', None)

    @property
    def chart(self) -> RegionChart:
        return self.groups.get('chart', None)

    @property
    def chartLayout(self) -> RegionChartLayout:
        return self.groups.get('chartLayout', None)

    @property
    def title(self) -> RegionTitle:
        return self.groups.get('title', None)

    @property
    def legend(self) -> RegionLegend:
        return self.groups.get('legend', None)
    
    @property
    def serverSideCondition(self) -> RegionServerSideCondition:
        return self.groups.get('serverSideCondition', None)
    
    @property
    def entityTitle(self) -> RegionEntityTitle:
        return self.groups.get('entityTitle', None)

    @property
    def genAI(self) -> RegionGenAI:
        return self.groups.get('genAI', None)
    
    @property
    def actionsMenu(self) -> RegionActionsMenu:
        return self.groups.get('actionsMenu', None)
    
    @property
    def download(self) -> RegionDownload:
        return self.groups.get('download', None)
    
    @property
    def page(self) -> RegionPage:
        return self.groups.get('page', None)
    
    @property
    def pageHeader(self) -> RegionPageHeader:
        return self.groups.get('pageHeader', None)

    @property
    def security(self) -> RegionSecurity:
        return self.groups.get('security', None)
    
    @property
    def toolbar(self) -> RegionToolbar:
        return self.groups.get('toolbar', None)
    
    @property
    def heading(self) -> RegionHeading:
        return self.groups.get('heading', None)

    @property
    def config(self) -> RegionConfig:
        return self.groups.get('config', None)
    
    
    # child

    @property
    def columns(self) -> list[Column]:
        return self.children.get('column', None)

    