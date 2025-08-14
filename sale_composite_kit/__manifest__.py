{
    'name': 'Sales Composite Items',
    'version': '1.0',
    'summary': 'Add Composite Items menu and tab in Sale quotations',
    'category': 'Sales',
    'depends': ['sale', 'product'],
    'data': [
        'views/sale_composite_item_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': False,
}
