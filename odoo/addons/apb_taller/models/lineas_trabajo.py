# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re


class LineaTrabajo(models.Model):
    _name = 'apb_taller.lineas_trabajo'
    _description = 'Líneas de trabajo de una orden'

    descripcion = fields.Text(string='Descripción', required=True)
    id_producto = fields.Char(string='ID Producto', required=True)
    precio_unitario = fields.Float(string='Precio unitario', digits=(6, 2), default=0.0)
    cantidad = fields.Integer(string='Cantidad', default=1)

    precio_total = fields.Float(
        string='Precio total',
        compute='_compute_precio_total',
        store=True,
        digits=(8, 2),
    )

    id_order = fields.Many2one(
        'apb_taller.ordenes',
        string='Orden',
        required=True
    )

    @api.depends('precio_unitario', 'cantidad')
    def _compute_precio_total(self):
        for rec in self:
            rec.precio_total = rec.precio_unitario * rec.cantidad

    @api.constrains('cantidad')
    def _check_cantidad(self):
        for rec in self:
            if rec.cantidad <= 0:
                raise ValidationError("La cantidad debe ser un número positivo.")

    @api.constrains('precio_unitario')
    def _check_precio_unitario(self):
        for rec in self:
            if rec.precio_unitario < 0:
                raise ValidationError("El precio unitario no puede ser negativo.")
