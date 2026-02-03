from odoo.exceptions import ValidationError
from odoo import models, fields, api


class Property(models.Model):
    _name = 'property'
    _description = 'Real Estate Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    name = fields.Char(required=True, translate=True,
                       string='Property Name', tracking=True)
    ref = fields.Char(default="New", readonly=True,
                      string='Reference', copy=False)
    description = fields.Text(string='Description')
    postcode = fields.Char(string='Postcode')
    date_availability = fields.Date(string='Available From')
    expected_selling_date = fields.Date(string='Expected Selling Date')
    is_late = fields.Boolean(
        string='Is Late', compute='_compute_is_late', store=True)
    expected_price = fields.Float(tracking=True, string='Expected Price')
    selling_price = fields.Float(tracking=True, string='Selling Price')
    diff = fields.Float(compute='_compute_diff',
                        store=True, string='Price Difference')
    bedrooms = fields.Integer(required=True, string='Bedrooms')
    living_area = fields.Integer(string='Living Area (sqm)')
    facades = fields.Integer(string='Facades')
    garage = fields.Boolean(string='Garage')
    garden = fields.Boolean(string='Garden')
    garden_area = fields.Integer(string='Garden Area (sqm)')
    garden_orientation = fields.Selection([
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west', 'West')
    ], default="north", string='Garden Orientation')
    owner_id = fields.Many2one('owner', string='Owner', tracking=True)
    owner_phone = fields.Char(related='owner_id.phone',
                              readonly=False, string='Owner Phone')
    owner_address = fields.Char(
        related='owner_id.address', readonly=False, string='Owner Address')
    tag_ids = fields.Many2many('tag', string='Tags')
    line_ids = fields.One2many(
        'property.line', 'property_id', string='Property Lines')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('closed', 'Closed'),
    ], default='draft', string='Status', required=True, tracking=True)

    _name_unique = models.Constraint(
        'UNIQUE(name)',
        'Property name must be unique!'
    )

    @api.constrains('bedrooms')
    def _bedrooms_checker(self):
        for req in self:
            if req.bedrooms == 0:
                raise ValidationError("Enter a valid number of bedrooms")

    @api.model_create_multi
    def create(self, value):
        res = super(Property, self).create(value)
        if res.ref == 'New':
            res.ref = self.env['ir.sequence'].next_by_code('property_sequence')
        return res

    def send_to_draft(self):
        for rec in self:
            rec.create_property_history(rec.state, 'draft')
            rec.state = "draft"

    def send_to_pending(self):
        for rec in self:
            rec.create_property_history(rec.state, 'pending')
            rec.state = "pending"

    def send_to_sold(self):
        for rec in self:
            rec.create_property_history(rec.state, 'sold')
            rec.state = "sold"

    def send_to_closed(self):
        for rec in self:
            rec.create_property_history(rec.state, 'closed')
            rec.state = "closed"

    @api.depends('expected_price', 'selling_price')
    def _compute_diff(self):
        for rec in self:
            rec.diff = rec.expected_price - rec.selling_price

    @api.depends('expected_selling_date')
    def _compute_is_late(self):
        today = fields.Date.today()
        for rec in self:
            rec.is_late = rec.expected_selling_date and rec.expected_selling_date < today

    @api.onchange('expected_price')
    def _onChange_expected_price(self):
        if self.expected_price < 0:
            return {
                'warning': {
                    'title': 'Warning',
                    'message': 'Expected price cannot be negative!',
                }
            }

    def check_if_selling_is_late(self):
        """Cron job to check late properties"""
        today = fields.Date.today()
        late_properties = self.search([
            ('expected_selling_date', '<', today),
            ('state', 'not in', ['sold', 'closed'])
        ])
        late_properties.write({'is_late': True})

    def create_property_history(self, old_status, new_status, reason=False):
        for rec in self:
            rec.env['property.history'].create({
                'user_id': rec.env.uid,
                'property_id': rec.id,
                'old_status': old_status,
                'new_status': new_status,
                'reason': reason
            })

    def action_open_change_state_wizard(self):
        action = self.env['ir.actions.actions']._for_xml_id(
            'real_estate.change_state_wizard_action')
        action['context'] = {'default_property_id': self.id}
        return action


class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line'
    _order = 'id'

    description = fields.Char(string='Description')
    area = fields.Float(string='Area (sqm)')
    property_id = fields.Many2one(
        'property', string='Property', required=True, ondelete='cascade')
