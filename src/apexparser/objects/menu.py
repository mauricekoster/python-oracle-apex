from . import ModelGroup, ModelComponent

class MenuLayout(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    

class MenuBehavior(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def target(self):
        return self.get('target')
    
    @property
    def targetUrl(self):
        return self.get('targetUrl')
    
    @property
    def linkAttributes(self):
        return self.get('linkAttributes')

    
class MenuAppearance(ModelGroup):
    @property
    def icon(self):
        return self.get('icon')
    

class Menu(ModelComponent):
    # Properties
    @property
    def type(self):
        return self.get('type')
    
    @property
    def label(self):
        return self.get('label')
    
    @property
    def parentMenu(self):
        return self.get('parentMenu')
    
    
    # Groups
    @property
    def layout(self) -> MenuLayout:
        return self.groups.get('layout', None)
    
    @property
    def behavior(self) -> MenuBehavior:
        return self.groups.get('behavior', None)
    
    @property
    def appearance(self) -> MenuAppearance:
        return self.groups.get('appearance', None)
    
    # Children