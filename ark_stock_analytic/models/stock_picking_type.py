# -*- coding: utf-8 -*-
from odoo import models, fields

class StockPickingType(models.Model):
    _inherit = 'stock.picking.type'

    is_required_analytic = fields.Boolean('Is Required Analytic', default=False)
