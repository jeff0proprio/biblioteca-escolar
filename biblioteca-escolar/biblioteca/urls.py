from django.contrib import admin
from django.urls import path
from livros import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.listar_livros, name='listar'),
    path('adicionar/', views.adicionar_livro, name='adicionar'),
    path('excluir/<int:id>/', views.excluir_livro, name='excluir'),
]
