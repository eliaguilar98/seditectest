# -*- coding: utf-8 -*-
from odoo import models, fields, api


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    target_margin_percent = fields.Float(
        string="Margen Objetivo (%)",
        help="Define el margen deseado (ej. 20%) para calcular el precio unitario. "
             "No modifica el cálculo nativo de margen real de Odoo.",
    )

    @api.onchange('target_margin_percent', 'purchase_price')
    def _onchange_target_margin_percent(self):
        """Recalcula el precio unitario solo cuando el usuario define un margen objetivo válido."""
        for line in self:
            if line.purchase_price > 0.0 and 0.0 < line.target_margin_percent < 1.0:
                line.price_unit = line.purchase_price / (1.0 - line.target_margin_percent)

    @api.onchange('product_id')
    def _onchange_product_id_reset_target_margin(self):
        """Al cambiar de producto, limpia el margen objetivo para respetar las tarifas nativas."""
        for line in self:
            line.target_margin_percent = 0.0
