from odoo import api, fields, models


class BiblioOrder(models.Model):
    _name = 'biblio.order'
    _description = 'Bon de commande de livres'
    _order = 'date desc, id desc'

    name = fields.Char('Numéro', required=True)
    supplier = fields.Char('Librairie', required=True)
    date = fields.Date('Date', default=fields.Date.context_today)
    paid = fields.Boolean('Payé')
    line_ids = fields.One2many('biblio.order.line', 'order_id', string='Lignes')
    amount_total = fields.Float('Total', compute='_compute_amount_total', store=True)

    @api.depends('line_ids.subtotal')
    def _compute_amount_total(self):
        for order in self:
            order.amount_total = sum(order.line_ids.mapped('subtotal'))


class BiblioOrderLine(models.Model):
    _name = 'biblio.order.line'
    _description = 'Ligne de bon de commande'

    order_id = fields.Many2one('biblio.order', required=True, ondelete='cascade')
    description = fields.Char('Livre', required=True)
    quantity = fields.Float('Quantité', default=1)
    unit_price = fields.Float('Prix unitaire')
    subtotal = fields.Float('Sous-total', compute='_compute_subtotal', store=True)

    @api.depends('quantity', 'unit_price')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.unit_price
