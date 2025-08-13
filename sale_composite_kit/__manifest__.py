{
    'name': 'Composite Products in Sales',
    'version': '1.0.0',
    'summary': 'Add composite/kit product support to Sales Orders (create component lines automatically)',
    'description': 'Create composite products (parent -> components) and auto insert component lines in sale orders.',
    'author': 'Sherby',
    'category': 'Sales',
    'depends': ['sale', 'product'],
    'data': [
        'views/product_views.xml',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3'
}