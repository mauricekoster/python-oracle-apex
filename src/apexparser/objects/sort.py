from . import ModelGroup, ModelComponent


class SortSort(ModelGroup):
    @property
    def direction(self):
        return self.get('direction')
    
    @property
    def nulls(self):
        return self.get('nulls')
    
    @property
    def sequence(self):
        return self.get('sequence')
    

class Sort(ModelComponent):

    # Properties

    @property
    def column(self):
        return self.get('column')

    # Groups
    
    @property
    def sort(self) -> SortSort:
        return self.groups.get('sort', None)
    
    