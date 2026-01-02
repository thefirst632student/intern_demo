# -*- coding: utf-8 -*-

from odoo import fields, models


class InternSkill(models.Model):
    _name = "intern.skill"
    _description = "Intern Skill"
    _order = "name"

    name = fields.Char(required=True)
    description = fields.Text()
