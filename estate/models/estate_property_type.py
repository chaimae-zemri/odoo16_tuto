from odoo import models, fields, api

class EstatePropertyType(models.Model):
    _name="estate.property.type"
    _description="Estate Property Type"
    _order='sequence,name'
    sequence = fields.Integer('Sequence')
    name=fields.Char(required=True)
    property_ids=fields.One2many('estate.property','property_type_id', string="Property Types")
    offer_ids=fields.One2many('estate.property.offer','property_type', string="Offer Types")
    offer_count = fields.Integer(compute='_compute_offer_count', string="Offer Count")

    _sql_constraints=[
        ('type_constraint','UNIQUE(name)','The type of the property must be unique')
    ]

    def _compute_offer_count(self):
        for record in self:
                record.offer_count=len(record.offer_ids)


