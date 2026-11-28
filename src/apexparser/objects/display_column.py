from . import ApexGroup, ApexObject

class DisplayColumnIdentification(ApexGroup):
    @property
    def column(self):
        return self.properties.get('column', None)

class DisplayColumnLayout(ApexGroup):
    @property
    def show(self):
        return self.properties.get('show', None)
    
    @property
    def frozen(self):
        return self.properties.get('frozen', None)
    
    @property
    def width(self):
        return self.properties.get('width', None)
    
    @property
    def sequence(self):
        return self.properties.get('sequence', None)
    

class DisplayColumn(ApexObject):
    # Properties
    @property
    def sequence(self):
        return self.properties.get('sequence', None)
    
    # Groups
    
    @property
    def identification(self) -> DisplayColumnIdentification:
        return self.groups.get('identification', None)

    @property
    def layout(self) -> DisplayColumnLayout:
        return self.groups.get('layout', None)
    
    