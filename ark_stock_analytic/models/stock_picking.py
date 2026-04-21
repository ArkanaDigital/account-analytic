# -*- coding: utf-8 -*-
from odoo import models, fields

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    is_required_analytic = fields.Boolean(
        'Is Required Analytic', 
        related='picking_type_id.is_required_analytic'
    )
