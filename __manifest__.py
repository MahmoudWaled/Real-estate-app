{
    'name': 'Real Estate',
    'version': '19.0.0.1.0',
    'author': 'Mahmoud Waled',
    'summary': 'A real estate management app',
    'description': 'This is a custom app for real estate management.',
    'depends': ['base', 'mail', 'sale'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/base_view.xml',
        'views/property_view.xml',
        'views/owner_view.xml',
        'views/tag_view.xml',
        'views/sale_order_view.xml',
        'views/property_history_view.xml',
        'wizard/change_state_wizard_view.xml',
        'reports/property_report.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'real_estate/static/assets/property.css'
        ]
    },
    'application': True,
    'category': 'Tools',
}
