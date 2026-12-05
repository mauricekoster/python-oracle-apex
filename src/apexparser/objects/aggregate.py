from . import ModelGroup, ModelComponent


class AggregateAdvanced(ModelGroup):
    @property
    def staticId(self):
        return self.get('staticId')
    
    @property
    def enabled(self):
        return self.get('enabled')
    

class Aggregate(ModelComponent):
    @property
    def function(self):
        return self.get('function')
    
    @property
    def column(self):
        return self.get('column')
    
    @property
    def function(self):
        return self.get('function')
    
    @property
    def showGrandTotal(self):
        return self.get('showGrandTotal')
    
    @property
    def tooltip(self):
        return self.get('tooltip')
    
    # Groups
    @property
    def advanced(self) -> AggregateAdvanced:
        return self.groups.get('advanced', None)
    
    