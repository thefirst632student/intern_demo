# -*- coding: utf-8 -*-
{
    "name": "Intern Demo",
    "summary": "Simple intern management for training/demo",
    "description": "Manage interns, departments, and skills with a compact demo module.",
    "author": "Demo",
    "website": "https://www.odoo.com",
    "category": "Human Resources",
    "version": "19.0.1.0.0",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "data/intern_demo_sequence.xml",
        "views/intern_views.xml",
    ],
    "demo": [
        "demo/demo.xml",
    ],
    "application": True,
    "license": "LGPL-3",
}
