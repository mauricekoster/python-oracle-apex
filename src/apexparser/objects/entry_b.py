from . import ModelGroup, ModelComponent


class EntryBExecution(ModelGroup):
    pass

class EntryBLink(ModelGroup):
    pass

class EntryB(ModelComponent):
    @property
    def name(self):
        return self.properties.get('name', "<NONAME>")
    
    @property
    def pageNumber(self):
        return self.properties.get('pageNumber', None)

