# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re


class Vehiculo(models.Model):
    _name = 'apb_taller.vehiculo'
    _description = 'Vehiculos de los clientes del taller'

    image_128 = fields.Image(string="Foto", max_width=128, max_height=128)
    matricula = fields.Char(string='Matricula', required=True, help='Introduce la matricula del vehiculo.')
    modelo = fields.Char(string='Modelo', required=True, help='Introduce el modelo del vehiculo.') 
    marca = fields.Char(string='Marca', required=True, help='Introduce la marca del vehiculo.')
    color = fields.Char(string='Color', help='Introduce el color del vehiculo.')
    year = fields.Integer(string='Año', required=True, help='Introduce el año del vehiculo.')
    bastidor = fields.Char(string='Bastidor', required=True, help='Introduce el numero de bastidor del vehiculo.')
    combustible = fields.Selection([
        ('0', 'Sin eleccion'),
        ('1', 'Gasolina'),
        ('2', 'Diesel'),
        ('3', 'GLP'),
        ('4', 'Hibrido'),
        ('5', 'Electrico'),
        ('6', 'Hidrogeno'),
        ('7', 'GNV'),
    ], string='Combustible', default = '0')
    id_cliente = fields.Many2one(
        'apb_taller.clientes',
        string='Cliente',
        required=True
    )
    ordenes_ids = fields.Many2many(
    'apb_taller.ordenes',
    'apb_taller_orden_vehiculo_rel',
    'vehiculo_id',
    'orden_id',
    string='Órdenes'
    )
    _sql_constraints = [
    ('matricula_uniq', 'unique(matricula)', 'La matrícula ya existe.'),
    ('bastidor_uniq', 'unique(bastidor)', 'El bastidor ya existe.'),
    ]

    @api.constrains('year')
    def _check_year(self):
        for rec in self:
            if rec.year is not None and (rec.year < 1886 or rec.year > fields.Date.today().year + 1):
                raise ValidationError("El año debe estar entre 1886 y el año actual más uno.")
            
    @api.constrains('kilometraje')
    def _check_kilometraje(self):
        for rec in self:
            if rec.kilometraje is not None and rec.kilometraje < 0:
                raise ValidationError("El kilometraje no puede ser negativo.")
            
    @api.constrains('combustible')
    def _check_combustible(self):
        for rec in self:
            if rec.combustible not in ['0', '1', '2', '3', '4', '5', '6', '7']:
                raise ValidationError("Tipo de combustible inválido.")
    @api.constrains('matricula')
    def _check_matricula(self):
        for rec in self:
            if rec.matricula and not re.match(r'^[A-Z0-9-]+$', rec.matricula):
                raise ValidationError("Matrícula inválida. Solo se permiten letras mayúsculas, números y guiones.")
    @api.constrains('bastidor')
    def _check_bastidor(self):
        for rec in self:
            if rec.bastidor and len(rec.bastidor) != 10:
                raise ValidationError("El número de bastidor debe tener 10 caracteres.")
    @api.constrains('color')
    def _check_color(self):
        for rec in self:
            if rec.color and not re.match(r'^[A-Za-z\s]+$', rec.color):
                raise ValidationError("El color solo puede contener letras y espacios.")
    @api.constrains('modelo')
    def _check_modelo(self):
        for rec in self:
            if rec.modelo and len(rec.modelo) < 2:
                raise ValidationError("El modelo debe tener al menos 2 caracteres.")
    @api.constrains('marca')
    def _check_marca(self):
        for rec in self:
            if rec.marca and len(rec.marca) < 2:
                raise ValidationError("La marca debe tener al menos 2 caracteres.")
    
    

    comentarios_combustible = fields.Char(string='Comentario al combustible', help='Indica algun comentario adicional al combustible')
    kilometraje = fields.Integer(string='Kilometraje', help='Introduce el numero de kilometros del vehiculo.')
    fecha_registro = fields.Date(string='Fecha registro', required=True, help='Introduce la fecha de registro del vehiculo.')
    fecha_matriculacion = fields.Date(string='Fecha matriculacion', required=True, help='Introduce la fecha de matriculacion del vehiculo.')
    vehicle_count = fields.Integer(string="Nº vehículos", default=1, readonly=True)
