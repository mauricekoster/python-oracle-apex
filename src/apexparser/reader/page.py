from ..objects import *
from . import make_region, make_page_item, make_button
from .utils import make_properties, make_group


def make_page_appearance(data):
    f = {
        'page-mode': 'pageMode',
        'dialog-template': 'dialogTemplate',
        'template-options': 'templateOptions',
    }    
    d = make_group(f, data)
    return PageAppearance(d)


def make_page(data):
    page = Page('page', data['id'])
    make_properties({
                    'name': 'name',
                    'title': 'title',
                    'alias': 'alias'
                }, 
                data, 'identification', page
                )


    if 'appearance' in data:
        a = make_page_appearance(data['appearance'])
        page.add_group('appearance', a)

    if 'regions' in data:
        for region in data['regions']:
            r = make_region(region)
            page.add_child('region', r)

    if 'page-items' in data:
        for page_item in data['page-items']:
            p = make_page_item(page_item)
            page.add_child('pageItem', p)

    if 'buttons' in data:
        for button in data['buttons']:
            b = make_button(button)
            page.add_child('button', b)

    return page
