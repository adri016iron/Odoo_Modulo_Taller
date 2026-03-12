# -*- coding: utf-8 -*-
{
    'name': 'apb_taller',
    'summary': 'Taller de reparación de vehículos',
    'description': 'Gestión de clientes, vehículos y órdenes de trabajo',
    'author': 'Adrian Poyatos',
    'website': 'https://www.educa2.madrid.org/web/iescanaveral',
    'category': 'Uncategorized',
    'version': '0.1',
    'images': ['static/description/icon.png'],
    'depends': ['base'],
    'data': [
        'views/clientes.xml',
        'views/vehiculo.xml',
        'views/ordenes.xml',
        'views/lineas_trabajo.xml',
        'views/vehiculo_search.xml',
        'security/apb_taller_groups.xml',
        'security/ir.model.access.csv',
        'views/apb_taller_menus.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}
