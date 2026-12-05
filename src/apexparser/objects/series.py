from . import ModelGroup, ModelComponent

class SeriesExecution(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    

class SeriesSource(ModelGroup):
    @property
    def location(self):
        return self.get('location')
    

class SeriesColumnMapping(ModelGroup):
    @property
    def label(self):
        return self.get('label')
    
    @property
    def value(self):
        return self.get('value')
    

class SeriesLine(ModelGroup):
    @property
    def type(self):
        return self.get('type')

    @property
    def width(self):
        return self.get('width')
    
    @property
    def style(self):
        return self.get('style')
    

class Series(ModelComponent):

    # Properties

    @property
    def name(self):
        return self.get('name')
    
    @property
    def type(self):
        return self.get('type')
    
    # Groups

    @property
    def execution(self) -> SeriesExecution:
        return self.groups.get('execution', None)

    @property
    def source(self) -> SeriesSource:
        return self.groups.get('source', None)
    
    @property
    def line(self) -> SeriesLine:
        return self.groups.get('line', None)
    
    @property
    def columnMapping(self) -> SeriesColumnMapping:
        return self.groups.get('columnMapping', None)
    
    