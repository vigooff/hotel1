#!/usr/bin/python
# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class booking(models.Model):
    """
    {
    "menu": 1,
    "sequence": 1
    }
    """

    _name = "smk.booking"
    _description = "Booking"
    _rec_name = "name"  # Menjadikan field 'name' sebagai nama tampilan utama record

    # Field utama yang WAJIB ada karena dipakai di view XML
    name = fields.Char(string=_("Booking Name"), required=True)

    # Field lain sesuai kebutuhan
    date_check_in = fields.Datetime(string=_("Date Check In"))
    date_check_out = fields.Datetime(string=_("Date Check Out"))
    is_booking = fields.Boolean(string=_("Is Booking"))

    # Monetary fields
    currency_id = fields.Many2one(
        'res.currency',
        string=_('Currency'),
        default=lambda self: self.env.company.currency_id.id
    )
    deposit = fields.Monetary(string=_("Deposit"), currency_field='currency_id')

    # Action methods
    def action_check_in(self):
        pass

    def action_check_out(self):
        pass

    def action_confirm(self):
        # Jika tidak mewarisi model yang punya action_confirm, jangan gunakan super()
        # Cukup isi logika Anda di sini (atau biarkan kosong sementara)
        pass

    def action_record_deposit(self):
        pass

    def action_reload_view(self):
        pass

    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': (self.name or '') + ' (Copy)'
        })
        return super(booking, self).copy(default)