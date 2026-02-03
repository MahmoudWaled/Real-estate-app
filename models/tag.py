from odoo import models, fields


class Tag(models.Model):
    _name = 'tag'
    _description = 'Property Tag'
    _order = 'name'

    name = fields.Char(required=True)
    color = fields.Integer('Color Index')
    property_ids = fields.Many2many('property', string='Properties')
