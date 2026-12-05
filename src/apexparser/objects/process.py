from . import ModelGroup, ModelComponent

class ProcessClear(ModelGroup):
    pass


class ProcessExecution(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')

    @property
    def point(self):
        return self.get('point')

    @property
    def runProcess(self):
        return self.get('runProcess')


class ProcessAdvanced(ModelGroup):
    @property
    def staticId(self):
        return self.get('staticId')

    @property
    def executionMappingIdentifier(self):
        return self.get('executionMappingIdentifier')


class ProcessSource(ModelGroup):
    @property
    def location(self):
        return self.get('location')

    @property
    def language(self):
        return self.get('language')

    @property
    def remoteServer(self):
        return self.get('remoteServer')
    
    @property
    def plsqlCode(self):
        return self.get('plsqlCode')

    @property
    def tableName(self):
        return self.get('tableName')
    
    @property
    def pkColumn(self):
        return self.get('pkColumn')
    
    @property
    def pkItem(self):
        return self.get('pkItem')


class ProcessTarget(ModelGroup):
    @property
    def tableName(self):
        return self.get('tableName')
    
    @property
    def pkColumn(self):
        return self.get('pkColumn')
    
    @property
    def pkItem(self):
        return self.get('pkItem')
    
    @property
    def returnKeyIntoItem(self):
        return self.get('returnKeyIntoItem')
    

class ProcessSuccessMessage(ModelGroup):
    @property
    def successMessage(self):
        return self.get('successMessage')


class ProcessError(ModelGroup):
    @property
    def errorMessage(self):
        return self.get('errorMessage')
    
    @property
    def displayLocation(self):
        return self.get('displayLocation')


class ProcessServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def value(self):
        return self.get('value')

    @property
    def whenButtonPressed(self):
        return self.get('whenButtonPressed')
    
    @property
    def item(self):
        return self.get('item')
    

class Process(ModelComponent):
    # Properties
    @property
    def name(self):
        return self.get('name')

    @property
    def type(self):
        return self.get('type')

    # Groups
    @property
    def source(self) -> ProcessSource:
        return self.groups.get('source', None)

    @property
    def execution(self) -> ProcessExecution:
        return self.groups.get('execution', None)

    @property
    def advanced(self) -> ProcessAdvanced:
        return self.groups.get('advanced', None)

    @property
    def target(self) -> ProcessTarget:
        return self.groups.get('target', None)
    
    @property
    def successMessage(self) -> ProcessSuccessMessage:
        return self.groups.get('successMessage', None)
    
    @property
    def error(self) -> ProcessError:
        return self.groups.get('error', None)
    
    @property
    def serverSideCondition(self) -> ProcessServerSideCondition:
        return self.groups.get('serverSideCondition', None)

    @property
    def clear(self) -> ProcessClear:
        return self.groups.get('clear', None)
    
    