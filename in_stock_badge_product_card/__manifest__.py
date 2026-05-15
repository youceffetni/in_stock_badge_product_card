{
    'name': 'Stock Badge Website',
    'version': '17.0.1.0.0',
    'category': 'Website',
    'summary': 'In Stock / Out of Stock badge on product cards',
    'author': 'Youcef Fetni',
    'depends': ['website_sale', 'stock'],
    'data': [
        'views/product_stock_badge.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'in_stock_badge_product_card/static/src/css/stock_badge.css',
        ],
    },
    'images': ['static/description/banner.png'],
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
