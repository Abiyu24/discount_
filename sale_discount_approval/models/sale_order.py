from odoo import api, fields, models, _
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

   
    state = fields.Selection(
        selection=[
            ('draft', 'Quotation'),
            ('sent', 'Quotation Sent'),
            ('discount_approval', 'Waiting for Discount Approval'),
            ('sale', 'Sales Order'),
            ('done', 'Locked'),
            ('cancel', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        tracking=True,
    )

    def action_confirm(self):
        # Get the current user's discount limit
        current_user_limit = self.env.user.sale_discount_limit

        # If user has no specific limit set, fall back to system parameter
        if current_user_limit == 0.0:
            current_user_limit = float(
                self.env['ir.config_parameter'].sudo().get_param('sale_discount_approval.sale_discount_limit', 0.0))

        is_manager = self.env.user.has_group(
            'sale_discount_approval.group_sales_discount_approval_manager')
        if not is_manager:
            for line in self.order_line:
                if line.discount > current_user_limit:
                    self.write({'state': 'discount_approval'})
                    self._send_approval_email()
                    raise UserError(_(
                        "Discount of {}% exceeds your limit of {}%. Order is waiting for approval."
                    ).format(line.discount, current_user_limit))

        return super().action_confirm()

    def action_approve_discount(self):
        self.action_confirm()  # Proceed to confirm after approval

    def action_submit_for_approval(self):
        self.write({'state': 'discount_approval'})

    def action_reject_discount(self):
        self.write({'state': 'draft'})  # Or cancel, based on needs
        # Optionally notify user

    def _send_approval_email(self):
        template = self.env.ref('sale_discount_approval.email_template_discount_approval')
        managers = self.env.ref('sale_discount_approval.group_sales_discount_approval_manager').users
        for manager in managers:
            template.send_mail(self.id, force_send=True, email_values={'recipient_ids': [(4, manager.partner_id.id)]})
            
            
