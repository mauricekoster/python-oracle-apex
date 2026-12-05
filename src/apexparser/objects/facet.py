from . import ModelGroup, ModelComponent


class FacetLabel(ModelGroup):

    @property
    def label(self):
        return self.get('label')

    @property
    def showLabelForCurrentFacet(self):
        return self.get('showLabelForCurrentFacet')


class FacetLov(ModelGroup):

    @property
    def type(self):
        return self.get('type')


class FacetLayout(ModelGroup):

    @property
    def sequence(self):
        return self.get('sequence')


class FacetListEntries(ModelGroup):

    @property
    def computeCounts(self):
        return self.get('computeCounts')

    @property
    def maxDisplayedEntries(self):
        return self.get('maxDisplayedEntries')


class FacetSource(ModelGroup):

    @property
    def databaseColumn(self):
        return self.get('databaseColumn')

    
class Facet(ModelComponent):

    # Properties

    @property
    def name(self):
        return self.get('name')

    @property
    def type(self):
        return self.get('type')

    # Groups
    
    @property
    def label(self) -> FacetLabel:
        return self.groups.get('label', None)

    @property
    def lov(self) -> FacetLov:
        return self.groups.get('lov', None)

    @property
    def layout(self) -> FacetLayout:
        return self.groups.get('layout', None)

    @property
    def list_entries(self) -> FacetListEntries:
        return self.groups.get('list-entries', None)

    @property
    def source(self) -> FacetSource:
        return self.groups.get('source', None)