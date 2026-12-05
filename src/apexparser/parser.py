from parsimonious import Grammar
from .objects import *
from pathlib import Path

from model_lang.parser import ModelParser, ModelComponent


class ApexParser(ModelParser):

    def __init__(self):
        component_object_map={
            'action': Action,
            'aggregate': Aggregate,
            'axis': Axis,
            'branch': Branch,
            'button': Button,
            'column': Column,
            'computation': Computation,
            'controlBreak': ControlBreak,
            'displayColumn': DisplayColumn,
            'dynamicAction': DynamicAction,
            'facet': Facet,
            'filter': Filter,
            'menu': Menu,
            'page': Page,
            'pageItem': PageItem,
            'process': Process,
            'region': Region,
            'savedReport': SavedReport,
            'series': Series,
            'sort': Sort,
            'validation': Validation,
        }
        group_object_map={
            'action': {
                'affectedElements': ActionAffectedElements,
                'appearance': ActionAppearance,
                'behavior': ActionBehavior,
                'execution': ActionExecution,
                'layout': ActionLayout,
                'settings': ActionSettings,
            },
            'column': {
                'appearance': ColumnAppearance
            },
            'page': {
                'appearance': PageAppearance
            },
            'pageItem': {
                'advanced': PageItemAdvanced,
                'appearance': PageItemAppearance,
                'default': PageItemDefault,
                'help': PageItemHelp,
                'label': PageItemLabel,
                'layout': PageItemLayout,
                'lov': PageItemLov,
                'serverSideCondition': PageItemServerSideCondition,
                'settings': PageItemSettings,
                'source': PageItemSource,
            },
            'process': {
                'clear': ProcessClear,
                'error': ProcessError,
                'execution': ProcessExecution,
                'serverSideCondition': ProcessServerSideCondition,
            },
            'region': {
                'accessibility': RegionAccessibility,
                'actionsMenu': RegionActionsMenu,
                'appearance': RegionAppearance,
                'chart': RegionChart,
                'chartLayout': RegionChartLayout,
                'componentAdvanced': RegionComponentAdvanced,
                'componentAppearance': RegionComponentAppearance,
                'config': RegionConfig,
                'download': RegionDownload,
                'entityTitle': RegionEntityTitle,
                'genAI': RegionGenAI,
                'heading': RegionHeading,
                'layout': RegionLayout,
                'legend': RegionLegend,
                'messages': RegionMessages,
                'page': RegionPage,
                'pageHeader': RegionPageHeader,
                'pagination': RegionPagination,
                'performance': RegionPerformance,
                'pluginAvatar': RegionPluginAvatar,
                'pluginBadge': RegionPluginBadge,
                'reportLayout': RegionReportLayout,
                'security': RegionSecurity,
                'serverSideCondition': RegionServerSideCondition,
                'settings': RegionSettings,
                'source': RegionSource,
                'title': RegionTitle,
                'toolbar': RegionToolbar,
            }
            
        }
        child_object_map={}
        super().__init__(component_object_map, group_object_map, child_object_map)



def parse_apex_file(apex_file: str | Path) -> list[ModelComponent] | ModelComponent | None:
    return ApexParser().parse_file(apex_file)

def parse_apex(data: str) -> list[ModelComponent] | ModelComponent | None:
    return ApexParser().parse(data)

