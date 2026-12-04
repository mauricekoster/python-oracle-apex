from . import ModelGroup, ModelComponent


class FacetLabel(ModelGroup):

    @property
    def label(self):
        return self.properties.get('label', None)

    @property
    def showLabelForCurrentFacet(self):
        return self.properties.get('showLabelForCurrentFacet', None)

class FacetLov(ModelGroup):

    @property
    def type(self):
        return self.properties.get('type', None)


class FacetLayout(ModelGroup):

    @property
    def sequence(self):
        return self.properties.get('sequence', None)


class FacetListEntries(ModelGroup):

    @property
    def computeCounts(self):
        return self.properties.get('computeCounts', None)

    @property
    def maxDisplayedEntries(self):
        return self.properties.get('maxDisplayedEntries', None)


class FacetSource(ModelGroup):

    @property
    def databaseColumn(self):
        return self.properties.get('databaseColumn', None)

    
class Facet(ModelComponent):

    @property
    def name(self):
        return self.properties.get('name', None)

    @property
    def type(self):
        return self.properties.get('type', None)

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