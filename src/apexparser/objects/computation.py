from . import ModelGroup, ModelComponent


class ComputationExecution(ModelGroup):
    @property
    def sequence(self):
        return self.properties.get('sequence', None)
    @property
    def point(self):
        return self.properties.get('point', None)


class ComputationComputation(ModelGroup):
    @property
    def sqlQuery(self):
        return self.properties.get('sqlQuery', None)

class ComputationSecurity(ModelGroup):
    @property
    def authorizationScheme(self):
        return self.properties.get('authorizationScheme', None)
    

class ComputationServerSideCondition(ModelGroup):
    @property
    def type(self):
        return self.properties.get('type', None)
    
    @property
    def item(self):
        return self.properties.get('item', None)
    

class Computation(ModelComponent):
    # Properties
    
    @property
    def itemName(self):
        return self.properties.get('itemName', None)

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
    