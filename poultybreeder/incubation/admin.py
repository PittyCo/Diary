from django.contrib import admin
from .models import IncubationDayProfile, BirdSpecies, IncubationBatch

# Register your models here.

admin.site.register(IncubationDayProfile)
admin.site.register(BirdSpecies)
admin.site.register(IncubationBatch)