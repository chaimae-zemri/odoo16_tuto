# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Tutorials',
    'category': 'Learning',
    'summary': 'Discovering and visualizing how things work in odoo',
    'version': '0.1',
    'description': "Blah Blah Blah",
    'author': "Chaimae",
    'website': 'https://www.odoo.com/page/crm',
    'depends': [
        'base'
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/estate_property_views.xml',
        'views/estate_property_offer_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_menus.xml',
        'views/res_users_views.xml'


    ],
    # data files containing optionally loaded demonstration data
    'demo': [
       # 'demo/demo_data.xml',
    ],
    'css': [],
    'installable': True,
    'application': True,
    'auto_install': False
}


