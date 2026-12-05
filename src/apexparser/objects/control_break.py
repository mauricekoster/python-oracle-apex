from . import ModelGroup, ModelComponent

class ControlBreakAdvanced(ModelGroup):
    @property
    def enabled(self):
        return self.get('enabled')
    

class ControlBreakLayout(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    

class ControlBreakSort(ModelGroup):
    @property
    def direction(self):
        return self.get('direction')
    
    @property
    def nulls(self):
        return self.get('nulls')
    

class ControlBreak(ModelComponent):
    # Properties
    @property
    def column(self):
        return self.get('column')
    
    # Groups
    @property
    def advanced(self) -> ControlBreakAdvanced:
        return self.groups.get('advanced', None)
    
    @property
    def layout(self) -> ControlBreakLayout:
        return self.groups.get('layout', None)
    
    @property
    def sort(self) -> ControlBreakSort:
        return self.groups.get('sort', None)
    