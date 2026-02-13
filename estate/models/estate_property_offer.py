from datetime import timedelta
from odoo.tools import float_compare


import odoo.exceptions

from odoo import fields, models, api

class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Estate Property Offer'
    _order = 'price desc'
    price = fields.Float(string="Price")
    status = fields.Selection(
        selection=[
            ('accepted', 'Accepted'),
            ('refused', 'Refused')
        ],
        copy=False,
        string="Status"
    )
    partner_id = fields.Many2one('res.partner' ,required=True, string="Partner")
    property_id = fields.Many2one('estate.property', required=True)
    validity = fields.Integer(default=7, string="Validity")
    date_deadline = fields.Date(string="Date of Deadline", compute='_compute_date_deadline', inverse='_set_date_deadline')
    property_type = fields.Many2one(related='property_id.property_type_id', string='Property Type', store=True)
    _sql_constraints = [('price_constraint','CHECK(price>0)','The price must be strictly positive')]



    @api.depends('validity','create_date')
    def _compute_date_deadline(self):
        for record in self:
            #record.date_deadline = record.create_date + timedelta(record.validity)
                if record.create_date:
                    start_date = record.create_date.date()
                else:
                    start_date = fields.Date.today()
                record.date_deadline = start_date + timedelta(days=record.validity)

    def _set_date_deadline(self):
        for record in self:
            #if record.create_date and record.date_deadline:
                #delta = record.date_deadline - record.create_date
                #record.validity = delta.days
                if record.date_deadline:
                    if record.create_date:
                        start_date = record.create_date.date()
                    else:
                        start_date = fields.Date.today()
                    delta = record.date_deadline - start_date
                    record.validity = delta.days


    def accept(self):
        for record in self:
            if any(offer.status == 'accepted' for offer in record.property_id.offer_ids):
                raise odoo.exceptions.UserError('Only one offer can be accepted')

            '''
            if record.price <= (record.property_id.expected_price*0.9):
                raise odoo.exceptions.UserError('Expected price must be higher than 90% of the selling price')
            '''

            limit = record.property_id.expected_price * 0.9

            if float_compare(record.price, limit, precision_digits=2) == -1:
                raise odoo.exceptions.UserError('The selling price must be at least 90% of the expected price!')
            record.status = 'accepted'
            record.property_id.state='offer_accepted'
            record.property_id.selling_price = record.price
            record.property_id.buyer = record.partner_id

            #then the other way
            '''
            record.property_id.write({
                'buyer': record.partner_id.id,
                'selling_price': record.price,
            })
            '''
        return True

    def refuse(self):
        for record in self:
            record.status = 'refused'
            if record.property_id.buyer == record.partner_id:
                record.property_id.selling_price = 0.0
                record.property_id.buyer = ""
        return True

    @api.model
    def create(self, vals):
        # 1. Get the Property Record
        property_record = self.env['estate.property'].browse(vals['property_id'])

        # 2. Check if the new offer is lower than existing offers
        if property_record.offer_ids:
            max_offer = max(property_record.offer_ids.mapped('price'))
            if vals.get('price') < max_offer:
                raise odoo.exceptions.UserError(f'The offer must be higher than {max_offer}')

        property_record.state = 'offer_received'

        return super(EstatePropertyOffer, self).create(vals)
