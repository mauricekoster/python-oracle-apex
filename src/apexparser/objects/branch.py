from . import ModelGroup, ModelComponent

class BranchExecution(ModelGroup):
    @property
    def sequence(self):
        return self.get('sequence')

    @property
    def point(self):
        return self.get('point')
    

class BranchBehavior(ModelGroup):
    @property
    def target(self):
        return self.get('target')


class BranchServerSideCondition(ModelGroup):
    @property
    def whenButtonPressed(self):
        return self.get('whenButtonPressed')
    

class Branch(ModelComponent):
    # Properties
    @property
    def name(self):
        return self.get('name')

    # Groups

    @property
    def behavior(self) -> BranchBehavior:
        return self.groups.get('behavior', None)

    @property
    def execution(self) -> BranchExecution:
        return self.groups.get('execution', None)

    @property
    def serverSideCondition(self) -> BranchServerSideCondition:
        return self.groups.get('serverSideCondition', None)
    