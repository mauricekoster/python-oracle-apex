from . import ModelGroup, ModelComponent, Entry


class Breadcrumb(ModelComponent):
    @property
    def name(self):
        return self.get('name', "<NONAME>")

    @property
    def entries(self) -> list[Entry]:
        return self.children.get('entry', None)

    def get_by(self, property_name, search_value):
        items = [x for x in self.entries if x.get(property_name) == search_value]
        if items:
            return items[0]
        else:
            return None
