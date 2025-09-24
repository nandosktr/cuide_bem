from django.db import models

# Create your models here.
class Idoso(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.PositiveIntegerField()
    condicoes_medicas = models.TextField(blank=True)
    responsavel = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Anotacao(models.Model):
    idoso = models.ForeignKey(Idoso, on_delete=models.CASCADE, related_name='anotacoes')
    data_hora = models.DateTimeField(auto_now_add=True)
    tipo = models.CharField(max_length=100)  # Ex: remédio, pressão, banho
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return f'{self.tipo} - {self.idoso.nome} - {self.data_hora.strftime("%d/%m %H:%M")}'
