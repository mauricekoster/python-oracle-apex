from . import ModelGroup, ModelComponent

class ControlBreakAdvanced(ModelGroup):
    @property
    def enabled(self):
        return self.properties.get('enabled', None)
    

class ControlBreakLayout(ModelGroup):
    @property
    def sequence(self):
        return self.properties.get('sequence', None)
    

class ControlBreakSort(ModelGroup):
    @property
    def direction(self):
        return self.properties.get('direction', None)
    
    @property
    def nulls(self):
        return self.properties.get('nulls', None)
    

class ControlBreak(ModelComponent):
    # Properties
    @property
    def column(self):
        return self.properties.get('column', None)
    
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
    