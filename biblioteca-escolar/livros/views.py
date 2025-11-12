from django.shortcuts import render, redirect
from .models import Livro

def listar_livros(request):
    livros = Livro.objects.all()
    return render(request, 'listar.html', {'livros': livros})

def adicionar_livro(request):
    if request.method == 'POST':
        titulo = request.POST['titulo']
        autor = request.POST['autor']
        genero = request.POST['genero']
        status = request.POST['status']
        Livro.objects.create(titulo=titulo, autor=autor, genero=genero, status=status)
        return redirect('/')
    return render(request, 'adicionar.html')

def excluir_livro(request, id):
    livro = Livro.objects.get(id=id)
    livro.delete()
    return redirect('/')
