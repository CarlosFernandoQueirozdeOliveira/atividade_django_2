from django.db import models

# Create your models here.

class Publicacao(models.Model):
    titulo = models.CharField(max_length=200)
    def __str__(self):
        return self.titulo
    
class Artigo(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField(max_length=100)
    publicacao = models.ManyToManyField(Publicacao)
    
    def __str__(self):
        return self.titulo



