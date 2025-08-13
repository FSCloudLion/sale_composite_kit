# -*- coding: utf-8 -*-
from odoo import api, fields, models

class SaleOrder(models.Model):
    _inherit = "sale.order"

    # Example: a simple extra field visible on the quotation/order form
    custom_note = fields.Char(string="Custom Note")

    # Example: hook into the confirm flow
    def action_confirm(self):
        # your custom logic before confirm
        for order in self:
            if order.custom_note:
                order.message_post(
                    body=f"Order confirmed with Custom Note: {order.custom_note}"
                )

        # call standard behavior
        res = super().action_confirm()

        # your custom logic after confirm
        # (e.g., notify, tag, etc.)
        return res


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    # Example: computed helper (for demo)
    custom_line_info = fields.Char(
        string="Custom Line Info",
        compute="_compute_custom_line_info",
        store=False
    )

    @api.depends("product_id", "product_uom_qty", "price_unit")
    def _compute_custom_line_info(self):
        for line in self:
            if line.product_id:
                line.custom_line_info = (
                    f"{line.product_id.display_name} x {line.product_uom_qty} @ {line.price_unit}"
                )
            else:
                line.custom_line_info = False