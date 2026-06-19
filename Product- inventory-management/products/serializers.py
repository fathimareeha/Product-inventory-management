from rest_framework import serializers
from .models import Products,VariantOption,ProductVariant,SubVariant,StockTransaction
from django.db.models import Sum

class ProductSerializer(serializers.ModelSerializer):
    current_stock = serializers.SerializerMethodField()    
    class Meta:
        model = Products
        fields = '__all__'
        read_only_fields = ['CreatedUser']

    def get_current_stock(self, obj):
        return (
            SubVariant.objects.filter(product=obj)
            .aggregate(total=Sum('stock'))['total'] or 0
        )
    
    def create(self, validated_data):
        from django.contrib.auth.models import User

        # TEMP FIX: assign first user
        validated_data["CreatedUser"] = User.objects.first()

        return super().create(validated_data)
    
class VariantOptionSerializer(serializers.ModelSerializer):
    variant_name = serializers.CharField(
        source='variant.name',
        read_only=True
    )

    product_name = serializers.CharField(
        source='variant.product.ProductName',
        read_only=True
    )

    class Meta:
        model = VariantOption
        fields = [
            'id',
            'variant',
            'variant_name',
            'product_name',
            'value'
        ]


class ProductVariantSerializer(serializers.ModelSerializer):
    options = VariantOptionSerializer(many=True, read_only=True)

    class Meta:
        model = ProductVariant
        fields = '__all__'
        
class SubVariantSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(
        source='product.ProductName',
        read_only=True
    )
    color_name = serializers.CharField(source='color', read_only=True)
    size_name = serializers.CharField(source='size', read_only=True)

    class Meta:
        model = SubVariant
        fields = [
            'id',
            'product',
            'product_name',
            'color',
            'color_name',
            'size',
            'size_name',
            'stock'
        ]
        
class StockTransactionSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(
        source='sub_variant.product.ProductName',
        read_only=True
    )
    color_name = serializers.CharField(
        source='sub_variant.color', read_only=True
    )
    size_name = serializers.CharField(
        source='sub_variant.size', read_only=True
    )
    class Meta:
        model = StockTransaction
        fields = '__all__'

    def create(self, validated_data):
        transaction = StockTransaction.objects.create(**validated_data)

        sub_variant = transaction.sub_variant

        # PURCHASE → increase stock
        if transaction.transaction_type == "PURCHASE":
            sub_variant.stock += transaction.quantity

        # SALE → decrease stock
        elif transaction.transaction_type == "SALE":
            if sub_variant.stock < transaction.quantity:
                raise serializers.ValidationError("Insufficient stock")

            sub_variant.stock -= transaction.quantity

        sub_variant.save()

        return transaction