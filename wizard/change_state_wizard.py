from odoo import models, fields


class ChangeState(models.TransientModel):
    _name = 'change.state'
    _description = 'Change Property State Wizard'

    property_id = fields.Many2one('property', string='Property', required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('closed', 'Closed'),
    ], default='draft', string='New State', required=True)
    reason = fields.Char(string='Reason')

    def action_confirm(self):
        self.ensure_one()
        if self.property_id.state == 'closed':
            self.property_id.state = self.state
            self.property_id.create_property_history(
                'closed', self.state, self.reason)
