# -*- coding: utf-8 -*-
{
    'name': 'Arkana: Stock Analytic',
    'version': '1.0',
    'category': 'Inventory/Inventory',
    'summary': 'Reposition Project field and Analytic Improvements in Stock Picking (Arkana)',
    'description': """
        Improvements for Analytic in Stock:
        1. Reposition Project field to be under Source Document.
        2. Add 'Is Required Analytic' toggle on Picking Type.
        3. Validate Analytic Distribution on Stock Move based on Picking Type configuration.
        4. Expedition and Shipping information improvements.
    """,
    'depends': ['project_stock', 'stock_analytic'],
    'data': [
        'views/stock_picking_type_views.xml',
        'views/stock_picking_views.xml',
    ],
    'installable': True,
    'license': 'LGPL-3',
}
