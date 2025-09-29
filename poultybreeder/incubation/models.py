from django.db import models

# Create your models here.


class BirdSpecies(models.Model):
    name = models.CharField(max_length=100)  # Вид птицы (курица, утка, гусь, индюк и т.п.)
    incubation_days = models.PositiveIntegerField()  # Общее кол-во дней инкубации

    def __str__(self):
        return self.name


class IncubationDayProfile(models.Model):
    species = models.ForeignKey(BirdSpecies, on_delete=models.CASCADE, related_name="day_profiles")
    day_number = models.PositiveIntegerField()  # День инкубации (1..N)
    temperature_c = models.DecimalField(max_digits=4, decimal_places=2)  # Температура °C
    humidity_percent = models.PositiveIntegerField()  # Влажность %
    turn_required = models.BooleanField(default=True)  # Нужно ли переворачивать яйца
    cooling_required = models.BooleanField(default=False)  # Нужно ли проветривание/охлаждение
    cooling_minutes = models.PositiveIntegerField(null=True, blank=True)  # Время охлаждения в минутах
    cooling_target_temp = models.DecimalField(max_digits=4, decimal_places=2, null=True,
                                              blank=True)  # До какой температуры остудить

    class Meta:
        unique_together = ("species", "day_number")
        ordering = ["day_number"]

    def __str__(self):
        return f"{self.species.name} - День {self.day_number}"
