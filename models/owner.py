from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Owner(models.Model):
    _name = 'owner'
    _description = 'Property Owner'
    _order = 'name'

    name = fields.Char(required=True, string='Owner Name')
    phone = fields.Char(string='Phone Number')
    address = fields.Char(string='Address')
    property_ids = fields.One2many('property', 'owner_id', string='Properties')
    property_count = fields.Integer(
        compute='_compute_property_count', string='Property Count')

    @api.depends('property_ids')
    def _compute_property_count(self):
        for owner in self:
            owner.property_count = len(owner.property_ids)
