# -*- coding: utf-8 -*-
from odoo import models, fields, api

class OpStudent(models.Model):
    _name = 'op.student'
    _description = 'Student'
    _inherits = {'res.partner': 'partner_id'}

    first_name = fields.Char(string='First Name', required=True)
    last_name = fields.Char(string='Last Name', required=True)
    name = fields.Char(string='Name', compute='_compute_name', store=True, readonly=True)

    # Link to res.partner
    partner_id = fields.Many2one(
        'res.partner', string='Partner', required=True, ondelete='cascade'
    )

    @api.depends('first_name', 'last_name')
    def _compute_name(self):
        for student in self:
            student.name = f"{student.first_name} {student.last_name}"

    # Personal Information
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender')
    birth_date = fields.Date(string='Birth Date')
    blood_group = fields.Selection([
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('O+', 'O+'), ('O-', 'O-'),
        ('AB+', 'AB+'), ('AB-', 'AB-')
    ], string='Blood Group')
    nationality = fields.Many2one('res.country', string='Nationality')
    visa_info = fields.Char(string='Visa Info')
    is_an_alumni = fields.Boolean(string='Is an Alumni?')

    # Contact Information
    mobile = fields.Char("Mobile")
    emergency_contact = fields.Char(string='Emergency Contact')

    # Other Information
    registration_number = fields.Char(string='Registration Number')
    library_card = fields.Char(string='Library Card')
    badge_id = fields.Char(string='Badge ID')
    category = fields.Char(string='Category')
    user_id = fields.Many2one('res.users', string='User')
    miscellaneous = fields.Text(string='Miscellaneous')

    def _migrate_student_name(self):
        for student in self.search([]):
            if student.name:
                parts = student.name.split(' ', 1)
                student.first_name = parts[0]
                if len(parts) > 1:
                    student.last_name = parts[1]
                else:
                    student.last_name = ' '
