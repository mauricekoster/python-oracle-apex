from . import ModelGroup, ModelComponent, Column


class ValidationValidation(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def plsqlFunctionBody(self):
        return self.get('plsqlFunctionBody')
    

class ValidationExecution(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    
    
class ValidationError(ModelGroup):
    @property
    def errorMessage(self):
        return self.get('errorMessage')
    
    @property
    def displayLocation(self):
        return self.get('displayLocation')
    
    @property
    def associatedItem(self):
        return self.get('associatedItem')
    
    @property
    def associatedColumn(self):
        return self.get('associatedColumn')


class ValidationServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def value(self):
        return self.get('value')


class Validation(ModelComponent):

    # Properties

    @property
    def name(self):
        return self.get('name')

    # Groups
    
    @property
    def execution(self) -> ValidationExecution:
        return self.groups.get('execution', None)
    
    @property
    def validation(self) -> ValidationValidation:
        return self.groups.get('validation', None)
    
    @property
    def error(self) -> ValidationError:
        return self.groups.get('error', None)
    
    @property
    def serverSideCondition(self) -> ValidationServerSideCondition:
        return self.groups.get('serverSideCondition', None)
    
        