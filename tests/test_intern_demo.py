# -*- coding: utf-8 -*-

from datetime import date

from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase


class TestInternDemo(TransactionCase):
    def setUp(self):
        super().setUp()
        self.Department = self.env["intern.department"]
        self.Intern = self.env["intern.demo"]

    def test_intern_sequence_and_duration(self):
        dept = self.Department.create({"name": "QA"})
        intern = self.Intern.create(
            {
                "name": "Test Intern",
                "department_id": dept.id,
                "start_date": date(2025, 1, 1),
                "end_date": date(2025, 1, 10),
            }
        )
        self.assertNotEqual(intern.code, "New")
        self.assertEqual(intern.duration_days, 10)
        self.assertEqual(intern.state, "draft")
        self.assertIn(intern.code, intern.display_name)

    def test_end_date_validation(self):
        dept = self.Department.create({"name": "Ops"})
        with self.assertRaises(ValidationError):
            self.Intern.create(
                {
                    "name": "Invalid Dates",
                    "department_id": dept.id,
                    "start_date": date(2025, 2, 1),
                    "end_date": date(2025, 1, 1),
                }
            )
