
from odoo import models, Command


class EstateProperty(models.Model):
    _inherit = "estate.property"


from odoo import Command


def sold(self):
    #print("this goes well chaimae no worries!")

    journal = self.env['account.journal'].search([('type', '=', 'sale')], limit=1)

    self.env['account.move'].create({
        "partner_id": self.buyer.id,
        "journal_id": journal.id,
        "move_type": "out_invoice",
        "invoice_line_ids": [
            Command.create({
                "name": "6% Commission on " + self.name,
                "quantity": 1,
                "price_unit": self.selling_price * 0.06,
            }),
            Command.create({
                "name": "Administrative Fees",
                "quantity": 1,
                "price_unit": 100.00,
            })
        ]
    })

    return super().sold()





''' 
    def sold(self):
        print("this goes well chaimae no worries!")
        journal=self.env['account.journal'].search([('type','=','sale')],limit=1)
        account = journal.default_account_id or self.env['account.account'].search([('account_type', '=', 'income')],
                                                                          limit=1)
        tax_name="Custom Tax 6%"
        tax= self.env['account.tax'].search([('name','=',tax_name),('type_tax_use','=','sale')],limit=1)

        if not tax:
            tax1=self.env['account.tax'].create({
                'name':'Tax 6%',
                'amount_type':'percent',
                'amount':6,
                'type_tax_use':'sale',
                'company_id':self.env.company.id
            })
        tax2=self.env['account.tax'].create({
            'name':'Administrative fees',
            'amount_type':'fixed',
            'amount':100.00,
            'type_tax_use':'sale',
            'company_id':self.env.company.id
        })



        self.env['account.move'].create(
            {
                "partner_id": self.buyer.id,
                "journal_id" : journal.id,
                "move_type": "out_invoice",
                "invoice_line_ids":[
                    Command.create({
                        "name":self.name,
                        "quantity":1,
                        "price_unit":self.selling_price,
                        "account_id": account.id,
                        "tax_ids": [Command.set(tax.ids)]
                    })
                ]
            }
        )
        return super().sold()
'''
