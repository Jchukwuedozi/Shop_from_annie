from django.db import models
from django.utils.text import slugify
import uuid
from pathlib import Path

# Create your models here.
def generate_product_id(instance):
   prefix = instance.name.upper()[:4]
   return f'{prefix}-{uuid.uuid4().hex[:8]}'

def product_image(instance, filename):
    file_path = Path(filename)
    name, ext = file_path.stem, file_path.suffix
    return f'/product/{name}-{uuid.uuid4().hex[:4]}{ext}'

class ProductCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Brand(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Size(models.Model):
    SIZE_TYPES = [
        ('clothing', 'clothing'),
        ('shoe', 'shoe'),
        ('bag', 'bag'),
    ]
    size_type = models.CharField(max_length=40, choices=SIZE_TYPES, blank=False, null=False)
    value = models.CharField(max_length=20)

    def __str__(self):
        return f'{self.size_type} - {self.value}'
    
class Product(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('U', 'Unisex'),
    ]
    category = models.ForeignKey(ProductCategory, on_delete=models.SET_NULL, blank=True, null=True)
    product_id = models.CharField(max_length=50, blank=True, null=False, editable=False, unique=True)
    name = models.CharField(max_length=250)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True, null=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_added = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **Kwargs):
        if not self.product_id:
            self.product_id = generate_product_id(self)
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **Kwargs)

    def __str__(self):
        return self.name

class ProductVariant(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variant')
    size = models.ForeignKey(Size, on_delete=models.PROTECT, blank=True, null=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, blank=False, null=False)
    colour = models.CharField(max_length=100, blank=False, null=False)
    quantity = models.PositiveBigIntegerField(default=0, blank=False, null=False)
    is_instock = models.BooleanField(default=False)

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    images = models.ImageField(upload_to=product_image)


