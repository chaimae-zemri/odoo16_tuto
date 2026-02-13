from odoo import fields, models

class EstatePropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Estate Property Tag'
    _order = 'name'
    name = fields.Char(required=True)
    color = fields.Integer()

    _sql_constraints = [
        ('tag_constraint', 'UNIQUE(name)', 'The tag of the property must be unique')
    ]