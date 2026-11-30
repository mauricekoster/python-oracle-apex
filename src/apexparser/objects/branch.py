from . import ApexGroup, ApexObject

class BranchExecution(ApexGroup):
    @property
    def sequence(self):
        return self.properties.get('sequence', None)

    @property
    def point(self):
        return self.properties.get('point', None)
    
    

class BranchBehavior(ApexGroup):
    @property
    def target(self):
        return self.properties.get('target', None)


class BranchServerSideCondition(ApexGroup):
    @property
    def whenButtonPressed(self):
        return self.properties.get('whenButtonPressed', None)
    

class Branch(ApexObject):
    # Properties
    @property
    def name(self):
        return self.properties.get('name', None)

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
    