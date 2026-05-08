from django.contrib import admin
from .models import Contribuable, TypeImpot, Recette

# Simple admin registration without custom classes
admin.site.register(Contribuable)
admin.site.register(TypeImpot)
admin.site.register(Recette)
