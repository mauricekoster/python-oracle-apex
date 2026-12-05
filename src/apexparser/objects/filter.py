from . import ModelGroup, ModelComponent

class FilterLabel(ModelGroup):
    @property
    def label(self):
        return self.get('label')
    

class FilterLov(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')
    

class FilterLayout(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    

class FilterSuggestions(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def staticValues(self):
        return self.get('staticValues')
    
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')
    
    @property
    def showLabel(self):
        return self.get('showLabel')


class FilterSource(ModelGroup):
    @property
    def databaseColumn(self):
        return self.get('databaseColumn')
    
    @property
    def dbColumns(self):
        return self.get('dbColumns')
    
    @property
    def dataType(self):
        return self.get('dataType')
    

class Filter(ModelComponent):
    # Properties
    @property
    def name(self):
        return self.get('name')
    
    @property
    def type(self):
        return self.get('type')
    
    # Groups

    @property
    def label(self) -> FilterLabel:
        return self.groups.get('label', None)
    
    @property
    def lov(self) -> FilterLov:
        return self.groups.get('lov', None)
    
    @property
    def layout(self) -> FilterLayout:
        return self.groups.get('layout', None)
    
    @property
    def suggestions(self) -> FilterSuggestions:
        return self.groups.get('suggestions', None)
    
    @property
    def source(self) -> FilterSource:
        return self.groups.get('source', None)
    
    