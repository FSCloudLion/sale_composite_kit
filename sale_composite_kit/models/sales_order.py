from odoo import models, fields, api

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    is_component = fields.Boolean(string='Is Component', default=False)
    parent_line_id = fields.Many2one('sale.order.line', string='Parent Line', ondelete='cascade')

    @api.model
    def create(self, vals):
        line = super().create(vals)

        if vals.get('is_component'):
            return line

        product = line.product_id
        if not product:
            return line

        comps = product.composite_line_ids
        if not comps:
            return line

        component_lines = []
        for comp in comps:
            qty = (line.product_uom_qty or 1.0) * (comp.qty_multiplier or 1.0)
            price_unit = comp.base_price if comp.base_price else comp.component_id.list_price or 0.0

            comp_vals = {
                'order_id': line.order_id.id,
                'product_id': comp.component_id.id,
                'name': comp.component_id.display_name,
                'product_uom_qty': qty,
                'product_uom': comp.component_id.uom_id.id,
                'price_unit': price_unit,
                'is_component': True,
                'parent_line_id': line.id,
            }
            component_lines.append((0, 0, comp_vals))

        if component_lines:
            line.order_id.write({'order_line': component_lines})

        return line

    def unlink(self):
        for rec in self:
            if rec.is_component and rec.parent_line_id:
                continue
            if rec.order_id and rec.order_id.order_line:
                comps = rec.order_id.order_line.filtered(lambda l: l.is_component and l.parent_line_id == rec)
                if comps:
                    comps.unlink()
        return super().unlink()