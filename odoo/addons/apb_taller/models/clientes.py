# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re


class Clientes(models.Model):
    _name = 'apb_taller.clientes'
    _description = 'Clientes del taller'

    name = fields.Char(string='Nombre Cliente', required=True, help='Introduce el nombre del cliente.')
    direccion = fields.Char(string='Direccion', required=True, help='Introduce la direccion del cliente.')
    edad = fields.Integer(string='Edad', required=True, help='Introduce la edad del cliente.')
    email = fields.Char(string='Email', required=True, help='Introduce el email del cliente.')
    telefono = fields.Char(string='Telefono', required=True, help='Introduce el telefono del cliente.')
    fecha_registro = fields.Date(string='Fecha registro', required=True, help='Introduce la fecha de registro del cliente.')

    user_id = fields.Many2one(
        'res.users',
        string='Responsable',
        default=lambda self: self.env.user,
        index=True,
        required=True,
        help='Usuario responsable de este cliente (para seguridad por propietario).'
    )

    tipo_cliente = fields.Selection([
        ('0', 'Empresa profesional'),
        ('1', 'Empresa logistica/transporte'),
        ('2', 'Particular'),
        ('3', 'Autonomo'),
        ('4', 'Sin seleccion')
    ], string='Tipo Cliente', default='4')

    vehiculos = fields.One2many('apb_taller.vehiculo', 'id_cliente', string='Vehículos')
    historial_ordenes = fields.One2many('apb_taller.ordenes', 'id_cliente', string='Órdenes')

    @api.constrains('edad')
    def _check_edad(self):
        for rec in self:
            if rec.edad is not None and rec.edad < 0:
                raise ValidationError("La edad no puede ser negativa.")

    @api.constrains('email')
    def _check_email(self):
        for rec in self:
            if rec.email and ('@' not in rec.email or '.' not in rec.email):
                raise ValidationError("Email inválido.")
