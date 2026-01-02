# -*- coding: utf-8 -*-

from odoo import fields, models


class InternDepartment(models.Model):
    _name = "intern.department"
    _description = "Intern Department"
    _order = "name"

    name = fields.Char(required=True)
    manager_id = fields.Many2one("res.users", string="Manager")
    intern_ids = fields.One2many("intern.demo", "department_id", string="Interns")
    intern_count = fields.Integer(compute="_compute_intern_count")

    def _compute_intern_count(self):
        for dept in self:
            dept.intern_count = len(dept.intern_ids)
