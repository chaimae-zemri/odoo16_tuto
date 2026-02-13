
import odoo.exceptions
from odoo import models, fields, api
from dateutil.relativedelta import relativedelta


class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Estate Property'
    _order= 'id desc'
    name = fields.Char(required=True)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(default=lambda self: fields.Date.today() + relativedelta(months=3),copy=False)
    garden_area = fields.Integer()
    expected_price = fields.Float(required=True)
    selling_price = fields.Float(readonly=True, copy=False)
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_orientation = fields.Selection(
        selection=[
            ('north', 'North'),
            ('south', 'South'),
            ('west', 'West'),
            ('east', 'East')
        ],
        string="Orientation"
    )
    active=fields.Boolean(default=True)
    state = fields.Selection(
        selection=[
            ('new', 'New'),
            ('offer_received', 'Offer Received'),
            ('offer_accepted', 'Offer Accepted'),
            ('sold', 'Sold'),
            ('cancelled', 'Cancelled'),
        ],
        string="State",
        default='new',
        required=True,
        copy=False
    )
    property_type_id=fields.Many2one("estate.property.type", string="Property", widget="no_create")
    buyer = fields.Many2one("res.partner", string="Buyer",  copy=False)
    salesperson = fields.Many2one("res.users", string="Salesperson",default=lambda self: self.env.user)
    tag_ids = fields.Many2many("estate.property.tag", string="Tags")
    offer_ids = fields.One2many("estate.property.offer","property_id", string="Offers")
    total_area = fields.Integer(compute="_compute_total_area", string="Total Area")
    best_offer = fields.Float(compute="_compute_best_offer", string="Best Offer")
    _sql_constraints = [
        ('expected_price_constraints', 'CHECK(expected_price > 0 )','The expected price  must be strictly positive'),
        ('selling_price_constraints', 'CHECK(selling_price >= 0 )','The selling price must be strictly positive')
    ]

    @api.depends('garden_area','living_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area=record.living_area + record.garden_area


    @api.depends('offer_ids')
    def _compute_best_offer(self):
        for record in self:
            if record.offer_ids:
                record.best_offer = max(record.offer_ids.mapped('price'))
            else:
                record.best_offer = 0

    @api.onchange('garden')
    def _onchange_garden(self):
        if self.garden:
            self.garden_area=10
            self.garden_orientation='north'

    @api.depends('state')
    def sold(self):
        if self.state == 'cancelled':
            raise odoo.exceptions.UserError("Cancelled properties can't be sold")
        else:
            self.state='sold'
        return True

    @api.depends('state')
    def cancelled(self):
        if self.state == 'sold':
            raise odoo.exceptions.UserError("Sold properties can't be cancelled")
        else:
            self.state='cancelled'
        return True


    @api.ondelete(at_uninstall=False)
    def _prevent_deletion(self):
        for record in self:
            if record.state in ['cancelled','new']:
                raise odoo.exceptions.UserError(" New or cancelled properties can't be deleted")



