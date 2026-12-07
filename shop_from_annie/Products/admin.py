from django.contrib import admin
from .models import Product, ProductCategory, ProductVariant, Brand, Size, ProductImage
# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    search_fields = ['category', 'name', 'description',]
    list_display = ['name', 'category', 'brand', 'gender', 'date_added', 'description',]
    list_filter = ['name', 'date_added',]

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    search_fields = ['name', 'description',]
    list_display = ['name', 'slug', 'description',]
    list_filter = ['name',]
   

@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    search_fields = ['product',]
    list_display = ['product', 'price', 'size', 'colour',]
    list_filter = ['product', 'price', 'size', 'colour',]

    
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'description',]
    

@admin.register(Size)
class SizeAdmin(admin.ModelAdmin):
    list_display = ['size_type', 'value',]
   

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'images',]
    


