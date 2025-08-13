from odoo import models, fields

class ProductCompositeLine(models.Model):
    _name = 'product.composite.line'
    _description = 'Composite Component for a Parent Product'

    parent_product_id = fields.Many2one(
        'product.product', string='Parent Product', required=True, ondelete='cascade'
    )
    component_id = fields.Many2one('product.product', string='Component Product', required=True)
    qty_multiplier = fields.Float(
        string='Qty Multiplier',
        default=1.0,
        help='Multiply parent line qty by this to compute component qty'
    )
    base_price = fields.Float(
        string='Base Price',
        help='Base price for the component (per unit). If 0 uses product list price'
    )

class ProductProduct(models.Model):
    _inherit = 'product.product'

    composite_line_ids = fields.One2many(
        'product.composite.line',
        'parent_product_id',
        string='Components'
    )