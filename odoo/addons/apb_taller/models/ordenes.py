# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re


class Ordenes(models.Model):
    _name = 'apb_taller.ordenes'
    _description = 'Ordenes de trabajo del taller'

    numero_orden = fields.Integer(
        string='Numero de la orden de trabajo',
        required=True,
        help='Introduce el numero de la orden.'
    )
    fecha_alta = fields.Date(
        string='Fecha alta',
        required=True,
        help='Introduce la fecha del alta de la orden.'
    )
    fecha_salida = fields.Date(
        string='Fecha salida',
        help='Introduce la fecha de salida de la orden.'
    )

    estado = fields.Selection([
        ('0', 'Entrada'),
        ('1', 'Revision mecanica'),
        ('2', 'A espera de piezas'),
        ('3', 'Finalizado'),
    ], string='Estado de la orden', default='0')

    id_cliente = fields.Many2one(
        'apb_taller.clientes',
        string='Cliente',
        required=True
    )

    vehiculos_ids = fields.Many2many(
        'apb_taller.vehiculo',
        'apb_taller_orden_vehiculo_rel',
        'orden_id',
        'vehiculo_id',
        string='Vehículos'
    )

    _sql_constraints = [
        ('numero_orden_uniq', 'unique(numero_orden)', 'El número de orden ya existe.'),
    ]

    @api.constrains('fecha_salida', 'fecha_alta')
    def _check_fecha_salida(self):
        for rec in self:
            if rec.fecha_salida and rec.fecha_alta and rec.fecha_salida < rec.fecha_alta:
                raise ValidationError("La fecha de salida no puede ser anterior a la fecha de alta.")

    @api.constrains('estado')
    def _check_estado(self):
        for rec in self:
            if rec.estado not in ['0', '1', '2', '3']:
                raise ValidationError("Estado de la orden inválido.")
