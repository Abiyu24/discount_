{
    'name': 'Sale Discount Approval',
    'version': '16.0.1.0.0',
    'category': 'Sales',
    'summary': 'Restrict discounts on sale orders and require approval',
    'author': 'Your Name or Leap4Logic Solutions',
    'website': 'https://yourwebsite.com',
    'license': 'OPL-1',
    'depends': ['sale_management', 'account', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',

        'data/mail_template_data.xml',
        'views/sale_order_views.xml',
        'views/res_users_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
