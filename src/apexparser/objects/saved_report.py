from . import ModelGroup, ModelComponent


class SavedReportDescription(ModelGroup):
    @property
    def description(self):
        return self.get('description')

    
class SavedReportView(ModelGroup):
    @property
    def chart(self):
        return self.get('chart')
    
    @property
    def groupBy(self):
        return self.get('groupBy')
    
    @property
    def pivot(self):
        return self.get('pivot')
    
    @property
    def default(self):
        return self.get('default')

    @property
    def rowsPerPage(self):
        return self.get('rowsPerPage')
    
    @property
    def stretchColumns(self):
        return self.get('stretchColumns')
    
    @property
    def settingsAreaExpanded(self):
        return self.get('settingsAreaExpanded')
    
    
class SavedReportSingleRowView(ModelGroup):
    @property
    def excludeNullValues(self):
        return self.get('excludeNullValues')
    
    @property
    def displayedColumns(self):
        return self.get('displayedColumns')
    

class SavedReport(ModelComponent):

    # Properties

    @property
    def name(self):
        return self.get('name')
    
    @property
    def visibility(self):
        return self.get('visibility')
    
    @property
    def staticId(self):
        return self.get('staticId')
    
    # Groups   
        
    @property
    def description(self) -> SavedReportDescription:
        return self.groups.get('description', None)
    
    @property
    def view(self) -> SavedReportView:
        return self.groups.get('view', None)
    
    @property
    def singleRowView(self) -> SavedReportSingleRowView:
        return self.groups.get('singleRowView', None)
    
    