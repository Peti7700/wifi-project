from django.db import models

class FrequencyBand(models.Model):
    TYPE_CHOICES = [
        ('LICENSED', 'Licencované pásmo'),
        ('UNLICENSED', 'Nelicencované (voľné) pásmo'),
    ]
    name = models.CharField(max_length=100, verbose_name="Názov pásma")
    frequency_range = models.CharField(max_length=100, verbose_name="Rozsah")
    band_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Typ licencie")
    description = models.TextField(verbose_name="Využitie")
    ctu_reference = models.URLField(blank=True, verbose_name="Odkaz na ČTÚ")

    def __str__(self):
        return self.name

class Technology(models.Model):
    name = models.CharField(max_length=100, verbose_name="Technológia")
    category = models.CharField(max_length=50, verbose_name="Kategória (5G, WiFi...)")
    related_bands = models.ManyToManyField(FrequencyBand, verbose_name="Využívané pásma")
    description = models.TextField(verbose_name="Popis", default="") # Pridal som popis

    def __str__(self):
        return self.name