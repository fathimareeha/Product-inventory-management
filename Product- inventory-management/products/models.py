from django.db import models

# Create your models here.
# products/models.py
import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _


class Products(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4,
    editable=False)
    ProductID = models.BigIntegerField(unique=True)
    ProductCode = models.CharField(max_length=255, unique=True)
    ProductName = models.CharField(max_length=255)
    ProductImage = models.ImageField(
    upload_to='uploads/',
    blank=True,
    null=True
)   
    CreatedDate = models.DateTimeField(auto_now_add=True)
    UpdatedDate = models.DateTimeField(blank=True, null=True)
    CreatedUser = models.ForeignKey('auth.User',
    related_name='user%(class)s_objects',

    on_delete=models.CASCADE)
    IsFavourite = models.BooleanField(default=False)
    Active = models.BooleanField(default=True)
    HSNCode = models.CharField(max_length=255, blank=True, null=True)
    TotalStock = models.DecimalField(default=0.00, max_digits=20,
    decimal_places=8, blank=True, null=True)
    class Meta:
        db_table = 'products_product'
        verbose_name = _('product')
        verbose_name_plural = _('products')
        unique_together = (('ProductCode', 'ProductID'),)
        ordering = ('-CreatedDate', 'ProductID')
        
        
class ProductVariant(models.Model):
    product = models.ForeignKey(
        Products,
        on_delete=models.CASCADE,
        related_name='variants'
    )
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
    
class VariantOption(models.Model):
    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.CASCADE,
        related_name='options'
    )
    value = models.CharField(max_length=100)

    def __str__(self):
        return self.value
    
    
class SubVariant(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)

    color = models.ForeignKey(
        VariantOption,
        on_delete=models.CASCADE,
        related_name="color_subvariants",
        limit_choices_to={"variant__name": "Color"}
    )

    size = models.ForeignKey(
        VariantOption,
        on_delete=models.CASCADE,
        related_name="size_subvariants",
        limit_choices_to={"variant__name": "Size"}
    )

    stock = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.color} - {self.size}"
    class Meta:
        unique_together = ('product', 'color', 'size')
class StockTransaction(models.Model):

    PURCHASE = 'PURCHASE'
    SALE = 'SALE'

    CHOICES = (
        (PURCHASE, 'Purchase'),
        (SALE, 'Sale'),
    )

    sub_variant = models.ForeignKey(
        SubVariant,
        on_delete=models.CASCADE,
        related_name='transactions'
    )

    transaction_type = models.CharField(
        max_length=20,
        choices=CHOICES
    )

    quantity = models.PositiveIntegerField()

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )