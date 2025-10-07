#!/usr/bin/python
# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class RoomType(models.Model):
    _name = "smk.room.type"
    _description = "Room Type"

    # ====== FIELDS ======
    name = fields.Char(string="Room Type Name", required=True)
    room_type_code = fields.Char(string=_("Room Type Code"))
    is_room_type = fields.Boolean(string=_("Is Room Type"))

    # ====== METHODS ======
    def action_reload_view(self):
        """Dummy method untuk reload view"""
        pass

    def copy(self, default=None):
        """Saat duplicate, tambahkan (Copy) pada nama"""
        default = dict(default or {})
        default.update({
            'name': (self.name or '') + ' (Copy)'
        })
        return super(RoomType, self).copy(default)
