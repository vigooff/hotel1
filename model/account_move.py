#!/usr/bin/python
#-*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class account_move(models.Model):
    """{ "menu": 0}"""
    # This model extends account.move to add hotel-specific fields
    _name = "account.move"
    _description = "Account Move (extended for Hotel)"


    def action_reload_view(self):
        pass


    _inherit = "account.move"


    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': self.name + ' (Copy)'
        })
        return super(account_move, self).copy(default)

    deposit_journal_id = fields.Many2one(comodel_name="account.journal",  string=_("Deposit Journal"))
