# -*- coding: utf-8 -*-
from odoo import models

class StockMove(models.Model):
    _inherit = 'stock.move'

    def _action_done(self, cancel_backorder=False):
        for rec in self:
            # Sync distribution ke move lines
            rec.move_line_ids.analytic_distribution = rec.analytic_distribution
            
            # Jika tipe operasi tidak mewajibkan analitik, skip validasi
            if not rec.picking_id.is_required_analytic:
                continue
            
            # Validasi distribusi analitik (akan raise error jika mandatory tapi kosong)
            rec._validate_distribution(
                **{
                    "product": rec.product_id.id,
                    "business_domain": "stock_move",
                    "company_id": rec.company_id.id,
                }
            )

        # Matikan validasi otomatis lainnya agar tidak redundant
        return super(StockMove, self.with_context(validate_analytic=False))._action_done(cancel_backorder=cancel_backorder)
