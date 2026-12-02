from django.db import models
from django.utils import timezone

class Cliente(models.Model):
    nome = models.CharField(max_length=20, default='digite seu nome: ')
    cpf = models.CharField(max_length=11)
    telefone = models.CharField(max_length=13)
    email = models.EmailField(default='digite seu email: ')

class Vendedor(models.Model):
    nome = models.CharField(max_length=20, default='digite seu nome: ')
    sobrenome = models.CharField(max_length=50)
    telefone = models.CharField(max_length=13)
    email = models.EmailField(default='digite seu email: ')

class Pedido(models.Model):
    ativo = models.BooleanField(default='Selecione para confirmar pedido')
    data_consulta = models.DateTimeField('Data: ')
    cliente_id = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    vendedor_id = models.ForeignKey(Vendedor, on_delete=models.CASCADE)
    status = models.CharField(
        default='A',
        max_length=1,
        choices=[
            ('A','Agendada'),
            ('X','Cancelada'),
            ('C','Confirmada'),
            ('R','Realizada'),
        ]
    )

class Produto(models.Model):
    nome = models.CharField(max_length=50, default='Insira o nome do produto: ')
    preco = models.IntegerField(default=0)
    estoque = models.IntegerField(default=0)
    status_estoque = models.CharField(max_length=20, default='ativo')




