from rest_framework import serializers
from .models import Category, Product, ProductImage, ProductVariant, Order, OrderItem

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']
        
class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'is_primary']
        
class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = ['id', 'size', 'color', 'stock']
        
class ProductSerializer(serializers.ModelSerializer):
    image = ProductImageSerializer(many = True, read_only = True)
    variants = ProductVariantSerializer(many = True, read_only = True)
    category_name = serializers.CharField(source = 'category.name', read_only = True)