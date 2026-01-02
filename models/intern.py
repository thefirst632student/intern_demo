# -*- coding: utf-8 -*-

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Intern(models.Model):
    _name = "intern.demo"
    _description = "Intern"
    _order = "start_date desc, name"

    _unique_code = models.Constraint('unique(code)', 'Intern code must be unique.')

    name = fields.Char(required=True)
    code = fields.Char(readonly=True, copy=False, default="New")
    department_id = fields.Many2one("intern.department", string="Department")
    mentor_id = fields.Many2one("res.users", string="Mentor")
    email = fields.Char()
    phone = fields.Char()
    start_date = fields.Date(default=fields.Date.today)
    end_date = fields.Date()
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("active", "Active"),
            ("done", "Completed"),
            ("cancelled", "Cancelled"),
        ],
        default="draft",
        required=True,
    )
    skill_ids = fields.Many2many("intern.skill", string="Skills")
    note = fields.Text(string="Notes")
    duration_days = fields.Integer(compute="_compute_duration_days", store=True)

    @api.depends("start_date", "end_date")
    def _compute_duration_days(self):
        for intern in self:
            if intern.start_date and intern.end_date:
                intern.duration_days = (intern.end_date - intern.start_date).days + 1
            else:
                intern.duration_days = 0

    @api.constrains("start_date", "end_date")
    def _check_dates(self):
        for intern in self:
            if intern.start_date and intern.end_date and intern.end_date < intern.start_date:
                raise ValidationError("End date must be on or after start date.")

    @api.model_create_multi
    def create(self, vals_list):
        sequence = self.env["ir.sequence"]
        for vals in vals_list:
            if vals.get("code", "New") == "New":
                vals["code"] = sequence.next_by_code("intern.demo") or "New"
        return super().create(vals_list)

    def name_get(self):
        result = []
        for intern in self:
            name = intern.name or ""
            code = intern.code or ""
            if code and code != "New":
                name = "[%s] %s" % (code, name)
            result.append((intern.id, name))
        return result
