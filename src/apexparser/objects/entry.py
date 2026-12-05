from . import ModelGroup, ModelComponent


class EntryExecution(ModelGroup):
    pass

class EntryLink(ModelGroup):
    pass

class Entry(ModelComponent):
    @property
    def name(self):
        return self.properties.get('name', "<NONAME>")
    
    @property
    def pageNumber(self):
        return self.properties.get('pageNumber', None)

