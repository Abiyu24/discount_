from odoo import fields, models

class ResUsers(models.Model):
    _inherit = 'res.users'

    sale_discount_limit = fields.Float(
        string='Maximum Discount Limit (%)',
        config_parameter='sale_discount_approval.sale_discount_limit'
    )