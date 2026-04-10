from django.db import models

# Create your models here.
from django.db import models


class Cotacao(models.Model):

    moeda = models.CharField(
        max_length=10,
        db_index=True
    )

    valor = models.DecimalField(
        max_digits=10,
        decimal_places=4
    )

    criado_em = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.moeda} - {self.valor}"