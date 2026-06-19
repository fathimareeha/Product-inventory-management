from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework import viewsets
from .models import Products, ProductVariant, VariantOption, SubVariant, StockTransaction
from .serializers import (
    ProductSerializer,
    ProductVariantSerializer,
    VariantOptionSerializer,
    SubVariantSerializer,
    StockTransactionSerializer
)

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Products.objects.all()
    serializer_class = ProductSerializer
    
class ProductVariantViewSet(viewsets.ModelViewSet):
    queryset = ProductVariant.objects.all()
    serializer_class = ProductVariantSerializer    

class VariantOptionViewSet(viewsets.ModelViewSet):
    queryset = VariantOption.objects.all()
    serializer_class = VariantOptionSerializer
    
class SubVariantViewSet(viewsets.ModelViewSet):
    queryset = SubVariant.objects.all()
    serializer_class = SubVariantSerializer
    
class StockTransactionViewSet(viewsets.ModelViewSet):
    queryset = StockTransaction.objects.all()
    serializer_class = StockTransactionSerializer