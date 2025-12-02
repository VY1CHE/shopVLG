from django.contrib import admin
from .models import *

# Register your models here.
class BrandsAdmin(admin.ModelAdmin):
    pass


class TypeSnickersAdmin(admin.ModelAdmin):
    pass


class CategorysAdmin(admin.ModelAdmin):
    pass


class ProductsAdmin(admin.ModelAdmin):
    pass


class SeasonsAdmin(admin.ModelAdmin):
    pass


class CommentsAdmin(admin.ModelAdmin):
    pass



admin.site.register(Brands, BrandsAdmin)
admin.site.register(TypeSnickers, TypeSnickersAdmin)
admin.site.register(Categorys, CategorysAdmin)
admin.site.register(Products, ProductsAdmin)
admin.site.register(Seasons, SeasonsAdmin)
admin.site.register(Comments, CommentsAdmin)