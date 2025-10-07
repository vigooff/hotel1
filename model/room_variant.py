#!/usr/bin/python
#-*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class RoomVariant(models.Model):
    """Room Variant

    Represents a specific variant of a room (for example: Sea View, Deluxe, etc.).
    """

    _name = "smk.room.variant"
    _description = "Room Variant"

    # ------------------
    # Fields
    # ------------------
    name = fields.Char(string=_("Name"), required=True, copy=False)
    room_type_id = fields.Many2one(
        comodel_name='smk.room.type',
        string=_('Room Type'),
        ondelete='set null',
        index=True,
    )
    price = fields.Float(string=_('Price per Night'), digits='Product Price')
    capacity = fields.Integer(string=_('Capacity'), default=1)
    description = fields.Text(string=_('Description'))
    active = fields.Boolean(string=_('Active'), default=True)

    # ------------------
    # Methods
    # ------------------
    def action_reload_view(self):
        """Placeholder method to trigger a view reload from the UI."""
        return True

    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': self.name + ' (Copy)'
        })
        return super(RoomVariant, self).copy(default)

