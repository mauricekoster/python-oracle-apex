from . import ModelGroup, ModelComponent

class DisplayColumnIdentification(ModelGroup):
    @property
    def column(self):
        return self.get('column')


class DisplayColumnLayout(ModelGroup):
    @property
    def show(self):
        return self.get('show')
    
    @property
    def frozen(self):
        return self.get('frozen')
    
    @property
    def width(self):
        return self.get('width')
    
    @property
    def sequence(self):
        return self.get('sequence')
    

class DisplayColumn(ModelComponent):
    # Properties
    @property
    def sequence(self):
        return self.get('sequence')
    
    # Groups
    
    @property
    def identification(self) -> DisplayColumnIdentification:
        return self.groups.get('identification', None)

    @property
    def layout(self) -> DisplayColumnLayout:
        return self.groups.get('layout', None)
    
    