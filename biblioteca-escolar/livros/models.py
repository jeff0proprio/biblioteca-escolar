from django.db import models

class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=[
        ('disponível', 'Disponível'),
        ('emprestado', 'Emprestado')
    ])

    def __str__(self):
        return f"{self.titulo} - {self.autor}"
