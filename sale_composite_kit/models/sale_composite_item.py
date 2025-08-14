from odoo import models, fields, api

class SaleCompositeItem(models.Model):
    _name = 'sale.composite.item'
    _description = 'Composite Item'

    name = fields.Char(string='Composite Item Name', required=True)
    product_ids = fields.Many2many('product.product', string='Products')

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    composite_item_ids = fields.Many2many('sale.composite.item', string='Composite Items')

    @api.onchange('composite_item_ids')
    def _onchange_composite_item_ids(self):
        lines = self.order_line.filtered(lambda l: l.composite_product_id)
        lines.unlink()  # remove previous composite product lines

        for composite in self.composite_item_ids:
            for product in composite.product_ids:
                self.order_line = self.order_line.create({
                    'order_id': self.id,
                    'product_id': product.id,
                    'name': product.name,
                    'product_uom_qty': 1,
                    'price_unit': product.lst_price,
                    'composite_product_id': composite.id,
                })

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    composite_product_id = fields.Many2one('sale.composite.item', string='Composite Product')
