from odoo import models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    def _is_in_stock(self):
        """Returns True if the forecasted quantity (virtual_available) is > 0."""
        self.ensure_one()
        return self.sudo().virtual_available > 0
