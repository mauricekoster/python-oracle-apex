from . import ModelGroup, ModelComponent

class AxisValue(ModelGroup):
    @property
    def min(self):
        return self.get('min')
    
    @property
    def max(self):
        return self.get('max')
    
    @property
    def format(self):
        return self.get('format')
    
    @property
    def decimalPlaces(self):
        return self.get('decimalPlaces')
    
    @property
    def currency(self):
        return self.get('currency')
    
    @property
    def pattern(self):
        return self.get('pattern')
    
    @property
    def formatScaling(self):
        return self.get('formatScaling')
    
    @property
    def baselineScaling(self):
        return self.get('baselineScaling')
    
    @property
    def scale(self):
        return self.get('scale')
    
    @property
    def step(self):
        return self.get('step')
    

class AxisMinorTicks(ModelGroup):
    @property
    def show(self):
        return self.get('show')
    
    @property
    def step(self):
        return self.get('step')
    

class Axis(ModelComponent):
    
    # Properties

    @property
    def name(self):
        return self.get('name')

    @property
    def showAxis(self):
        return self.get('showAxis')
    
    @property
    def title(self):
        return self.get('title')
    
    # Groups

    @property
    def value(self) -> AxisValue:
        return self.groups.get('value', None)
    
    @property
    def minorTicks(self) -> AxisMinorTicks:
        return self.groups.get('minorTicks', None)
    
    