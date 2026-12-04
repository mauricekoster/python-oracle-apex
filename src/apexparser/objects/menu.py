from . import ModelGroup, ModelComponent

class MenuLayout(ModelGroup):
    @property
    def sequence(self):
        return self.properties.get('sequence', None)
    

class MenuBehavior(ModelGroup):
    @property
    def type(self):
        return self.properties.get('type', None)
    
    @property
    def target(self):
        return self.properties.get('target', None)
    
    @property
    def targetUrl(self):
        return self.properties.get('targetUrl', None)
    
    @property
    def linkAttributes(self):
        return self.properties.get('linkAttributes', None)

    
class MenuAppearance(ModelGroup):
    @property
    def icon(self):
        return self.properties.get('icon', None)
    

class Menu(ModelComponent):
    # Properties
    @property
    def type(self):
        return self.properties.get('type', None)
    
    @property
    def label(self):
        return self.properties.get('label', None)
    
    @property
    def parentMenu(self):
        return self.properties.get('parentMenu', None)
    
    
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