from odoo import models, fields


class Users(models.Model):
    _inherit = "res.users"
    _description = "Users"

    property_ids = fields.One2many('estate.property','salesperson',
                                   string="Property", domain=[('state', 'in', ['new', 'offer_received'])])