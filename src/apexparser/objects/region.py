from . import ModelGroup, ModelComponent, Column

class RegionLayout(ModelGroup):
    @property
    def sequence(self):
        return self.properties.get('sequence', None)

    @property
    def parentRegion(self):
        return self.properties.get('parentRegion', None)

    @property
    def slot(self):
        return self.properties.get('slot', None)

    @property
    def startNewRow(self):
        return self.properties.get('startNewRow', None)
    

class RegionAppearance(ModelGroup):
    @property
    def template(self):
        return self.properties.get('template', None)
    
    @property
    def templateOptions(self):
        return self.properties.get('templateOptions', None)
    
    @property
    def cssClasses(self):
        return self.properties.get('cssClasses', None)
    
    @property
    def icon(self):
        return self.properties.get('icon', None)
    
    @property
    def renderComponents(self):
        return self.properties.get('renderComponents', None)
    

class RegionGenAI(ModelGroup):
    @property
    def naturalLanguageSupport(self):
        return self.properties.get('naturalLanguageSupport', None)
    
    
class RegionActionsMenu(ModelGroup):
    @property
    def savePublicReport(self):
        return self.properties.get('savePublicReport', None)
    

class RegionDownload(ModelGroup):
    @property
    def formats(self):
        return self.properties.get('formats', None)
    

class RegionTitle(ModelGroup):
    @property
    def title(self):
        return self.properties.get('title', None)

    @property
    def advancedFormatting(self):
        return self.properties.get('advancedFormatting', None)

    @property
    def column(self):
        return self.properties.get('column', None)

    @property
    def htmlExpression(self):
        return self.properties.get('htmlExpression', None)
    
    @property
    def cssClasses(self):
        return self.properties.get('cssClasses', None)
    
    
    
class RegionSource(ModelGroup):
    @property
    def list(self):
        return self.properties.get('list', None)
    
    @property
    def breadcrumb(self):
        return self.properties.get('breadcrumb', None)
    
    @property
    def filteredRegion(self):
        return self.properties.get('filteredRegion', None)
    
    @property
    def type(self):
        return self.properties.get('type', None)
    
    @property
    def sqlQuery(self):
        return self.properties.get('sqlQuery', None)
    
    @property
    def plsqlFunctionBody(self):
        return self.properties.get('plsqlFunctionBody', None)

    @property
    def location(self):
        return self.properties.get('location', None)
    
    @property
    def htmlCode(self):
        return self.properties.get('htmlCode', None)
    
    

class RegionAdvanced(ModelGroup):
    pass


class RegionComponentAppearance(ModelGroup):
    @property
    def display(self):
        return self.properties.get('display', None)
    @property
    def layout(self):
        return self.properties.get('layout', None)
    @property
    def gridColumns(self):
        return self.properties.get('gridColumns', None)
    @property
    def listTemplate(self):
        return self.properties.get('listTemplate', None)
    @property
    def breadcrumbTemplate(self):
        return self.properties.get('breadcrumbTemplate', None)
    @property
    def cssClasses(self):
        return self.properties.get('cssClasses', None)
    @property
    def templateOptions(self):
        return self.properties.get('templateOptions', None)
    @property
    def templateType(self):
        return self.properties.get('templateType', None)
    @property
    def template(self):
        return self.properties.get('template', None)
    @property
    def customAttributes(self):
        return self.properties.get('customAttributes', None)
    @property
    def showNullValuesAs(self):
        return self.properties.get('showNullValuesAs', None)
    @property
    def selectFirstRow(self):
        return self.properties.get('selectFirstRow', None)
    @property
    def fixedRowHeight(self):
        return self.properties.get('fixedRowHeight', None)


class RegionImage(ModelGroup):
    pass

class RegionChart(ModelGroup):
    @property
    def type(self):
        return self.properties.get('type', None)


class RegionChartLayout(ModelGroup):
    @property
    def maxWidth(self):
        return self.properties.get('maxWidth', None)
    
    @property
    def height(self):
        return self.properties.get('height', None)


class RegionLegend(ModelGroup):
    @property
    def show(self):
        return self.properties.get('show', None)
    
    @property
    def title(self):
        return self.properties.get('title', None)
    
    @property
    def selector(self):
        return self.properties.get('selector', None)
    
    @property
    def cssClasses(self):
        return self.properties.get('cssClasses', None)
    
    @property
    def fontColor(self):
        return self.properties.get('fontColor', None)
    
    @property
    def position(self):
        return self.properties.get('position', None)
    
    @property
    def hideAndShowBehavior(self):
        return self.properties.get('hideAndShowBehavior', None)
    
    @property
    def fontFamily(self):
        return self.properties.get('fontFamily', None)
    
    @property
    def fontStyle(self):
        return self.properties.get('fontStyle', None)
    
    @property
    def fontSize(self):
        return self.properties.get('fontSize', None)
        

class RegionSettings(ModelGroup):
    @property
    def timeAxisType(self):
        return self.properties.get('timeAxisType', None)
    
    @property
    def zoomAndScroll(self):
        return self.properties.get('zoomAndScroll', None)

    @property
    def overline(self):
        return self.properties.get('overline', None)
        
    @property
    def outputAs(self):
        return self.properties.get('outputAs', None)

    @property
    def displayColumn(self):
        return self.properties.get('displayColumn', None)
    
    @property
    def startDateColumn(self):
        return self.properties.get('startDateColumn', None)
    
    @property
    def additionalCalendarViews(self):
        return self.properties.get('additionalCalendarViews', None)
    
    @property
    def maxEventsDay(self):
        return self.properties.get('maxEventsDay', None)

    @property
    def export(self):
        return self.properties.get('export', None)

    @property
    def supplementalInfo(self):
        return self.properties.get('supplementalInfo', None)
    
    @property
    def viewEditLink(self):
        return self.properties.get('viewEditLink', None)
    
    
    
class RegionPluginAvatar(ModelGroup):
    @property
    def icon(self):
        return self.properties.get('icon', None)


class RegionPluginBadge(ModelGroup):
    @property
    def label(self):
        return self.properties.get('label', None)
    @property
    def value(self):
        return self.properties.get('value', None)
    @property
    def state(self):
        return self.properties.get('state', None)
    @property
    def columnWidth(self):
        return self.properties.get('columnWidth', None)


class RegionPagination(ModelGroup):
    @property
    def type(self):
        return self.properties.get('type', None)
    
    @property
    def displayPosition(self):
        return self.properties.get('displayPosition', None)
    
    @property
    def partialPageRefresh(self):
        return self.properties.get('partialPageRefresh', None)
    
    @property
    def showTotalCount(self):
        return self.properties.get('showTotalCount', None)
    
    @property
    def maxRowsToDisplay(self):
        return self.properties.get('maxRowsToDisplay', None)
    
    @property
    def cardsPerPage(self):
        return self.properties.get('cardsPerPage', None)
    
    @property
    def entitiesPerPage(self):
        return self.properties.get('entitiesPerPage', None)

    @property
    def initialEntitiesCount(self):
        return self.properties.get('initialEntitiesCount', None)
    

class RegionAccessibility(ModelGroup):
    @property
    def useLandmark(self):
        return self.properties.get('useLandmark', None)
    @property
    def landmarkType(self):
        return self.properties.get('landmarkType', None)
    @property
    def landmarkLabel(self):
        return self.properties.get('landmarkLabel', None)


class RegionReportLayout(ModelGroup):
    @property
    def numberOfRowsType(self):
        return self.properties.get('numberOfRowsType', None)
    @property
    def numberOfRows(self):
        return self.properties.get('numberOfRows', None)
    @property
    def item(self):
        return self.properties.get('item', None)


class RegionPerformance(ModelGroup):
    @property
    def maxRowsToProcess(self):
        return self.properties.get('maxRowsToProcess', None)
    
    @property
    def lazyLoading(self):
        return self.properties.get('lazyLoading', None)


class RegionMessages(ModelGroup):
    @property
    def whenNoDataFound(self):
        return self.properties.get('whenNoDataFound', None)
    
    @property
    def whenMoreDataFound(self):
        return self.properties.get('whenMoreDataFound', None)
    
    @property
    def noDataFoundIcon(self):
        return self.properties.get('noDataFoundIcon', None)


class RegionComponentAdvanced(ModelGroup):
    @property
    def stripHtml(self):
        return self.properties.get('stripHtml', None)
    @property
    def sortNulls(self):
        return self.properties.get('sortNulls', None)
    @property
    def customSvgStyles(self):
        return self.properties.get('customSvgStyles', None)
    @property
    def oracleTextIndexColumn(self):
        return self.properties.get('oracleTextIndexColumn', None)
    @property
    def emailFromAddress(self):
        return self.properties.get('emailFromAddress', None)
    @property
    def initJavaScriptFunction(self):
        return self.properties.get('initJavaScriptFunction', None)
    @property
    def regionAlias(self):
        return self.properties.get('regionAlias', None)
    @property
    def reportIdItem(self):
        return self.properties.get('reportIdItem', None)
    @property
    def maxRowsPerPageInSelector(self):
        return self.properties.get('maxRowsPerPageInSelector', None)

class RegionServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.properties.get('type', None)
    
    @property
    def language(self):
        return self.properties.get('language', None)
    
    @property
    def sqlExpression(self):
        return self.properties.get('sqlExpression', None)

class RegionEntityTitle(ModelGroup):
    @property
    def singular(self):
        return self.properties.get('singular', None)
    
    @property
    def plural(self):
        return self.properties.get('plural', None)
    

class RegionPage(ModelGroup):
    @property
    def borderWidth(self):
        return self.properties.get('borderWidth', None)
    
    @property
    def borderColor(self):
        return self.properties.get('borderColor', None)


class RegionPageHeader(ModelGroup):
    @property
    def pageHeaderText(self):
        return self.properties.get('pageHeaderText', None)
    
class RegionSecurity(ModelGroup):
    @property
    def authorizationScheme(self):
        return self.properties.get('authorizationScheme', None)
    
    @property
    def escapeSpecialChars(self):
        return self.properties.get('escapeSpecialChars', None)


class RegionToolbar(ModelGroup):
    @property
    def controls(self):
        return self.properties.get('controls', None)

    @property
    def show(self):
        return self.properties.get('show', None)
    
    @property
    def addButtonLabel(self):
        return self.properties.get('addButtonLabel', None)
    
class RegionHeading(ModelGroup):
    @property
    def fixedTo(self):
        return self.properties.get('fixedTo', None)
    

class RegionConfig(ModelGroup):
    @property
    def buildOption(self):
        return self.properties.get('buildOption', None)
    

class Region(ModelComponent):
    # direct

    @property
    def name(self):
        return self.properties.get('name', None)

    @property
    def title(self):
        return self.properties.get('title', None)

    @property
    def type(self):
        return self.properties.get('type', None)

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
        return [x for x in self.children if isinstance(x, Column)]

    