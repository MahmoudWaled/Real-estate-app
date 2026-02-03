from odoo import models, fields


class PropertyHistory(models.Model):
    _name = 'property.history'
    _description = 'Property History'
    _order = 'create_date desc'

    user_id = fields.Many2one('res.users', string='Changed By', required=True, default=lambda self: self.env.user)
    property_id = fields.Many2one('property', string='Property', required=True, ondelete='cascade')
    old_status = fields.Char(string='Old State')
    new_status = fields.Char(string='New State')
    reason = fields.Char(string='Reason')
    create_date = fields.Datetime(string='Changed Date', readonly=True)
