from rest_framework import serializers
from .models import Product, Review, Seller
from .risk import assess_review

class SellerSerializer(serializers.ModelSerializer):
    class Meta: model=Seller; fields='__all__'
class ProductSerializer(serializers.ModelSerializer):
    seller_name=serializers.CharField(source='seller.name',read_only=True)
    class Meta: model=Product; fields=['id','name','category','price','seller','seller_name']
class ReviewSerializer(serializers.ModelSerializer):
    author_name=serializers.CharField(source='author.username',read_only=True)
    product_name=serializers.CharField(source='product.name',read_only=True)
    class Meta:
        model=Review
        fields=['id','product','product_name','author','author_name','rating','title','body','verified_purchase','created_at','risk_score','risk_reasons','status']
        read_only_fields=['author','risk_score','risk_reasons','status']
    def create(self, validated):
        review=Review.objects.create(author=self.context['request'].user, **validated)
        review.risk_score, review.risk_reasons=assess_review(review)
        review.status=Review.Status.FLAGGED if review.risk_score >= .40 else Review.Status.PENDING
        review.save(); return review
