from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Products)
admin.site.register(ProductVariant)
admin.site.register(VariantOption)
admin.site.register(SubVariant)
admin.site.register(StockTransaction)