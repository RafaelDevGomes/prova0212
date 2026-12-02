from django.contrib import admin
from sistema import models

@admin.register(models.Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cpf', 'telefone', 'email')

@admin.register(models.Vendedor)
class VendedorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'sobrenome', 'telefone', 'email')

@admin.register(models.Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('ativo', 'data_consulta', 'cliente_id', 'vendedor_id', 'status')

@admin.register(models.Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'estoque', 'status_estoque')