from . import ModelGroup, ModelComponent


class ComputationExecution(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')
    @property
    def point(self):
        return self.get('point')


class ComputationComputation(ModelGroup):
    @property
    def sqlQuery(self):
        return self.get('sqlQuery')


class ComputationSecurity(ModelGroup):
    @property
    def authorizationScheme(self):
        return self.get('authorizationScheme')
    

class ComputationServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.get('type')
    
    @property
    def item(self):
        return self.get('item')
    

class Computation(ModelComponent):
    # Properties
    
    @property
    def itemName(self):
        return self.get('itemName')

    # Groups
    
    @property
    def execution(self) -> ComputationExecution:
        return self.groups.get('execution', None)

    @property
    def computation(self) -> ComputationComputation:
        return self.groups.get('computation', None)

    @property
    def serverSideCondition(self) -> ComputationServerSideCondition:
        return self.groups.get('serverSideCondition', None)

    @property
    def security(self) -> ComputationSecurity:
        return self.groups.get('security', None)
    