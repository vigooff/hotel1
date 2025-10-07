#!/usr/bin/python
#-*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class amenity(models.Model):
    """{ "menu": 2 }"""

    _name = "smk.amenity"
    _description = "Amenity"
    _rec_name = "name"  # Opsional: agar record ditampilkan sebagai "name" di dropdown, dll.

    name = fields.Char(string=_("Amenity Name"), required=True)  # <-- BARIS INI DITAMBAHKAN

    is_amenty = fields.Boolean(string=_("Is Amenty"))

    amenity_type_id = fields.Many2one(
        comodel_name="smk.amenity_type",
        string=_("Amenity Type")
    )

    def action_reload_view(self):
        pass

    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': (self.name or '') + ' (Copy)'
        })
        return super(amenity, self).copy(default)