from django.conf import settings
from django.db import models

class Seller(models.Model):
    name=models.CharField(max_length=160)
    risk_score=models.FloatField(default=0)
    def __str__(self): return self.name

class Product(models.Model):
    seller=models.ForeignKey(Seller,on_delete=models.CASCADE,related_name='products')
    name=models.CharField(max_length=200)
    category=models.CharField(max_length=80)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    def __str__(self): return self.name

class Review(models.Model):
    class Status(models.TextChoices):
        PENDING='PENDING'; APPROVED='APPROVED'; FLAGGED='FLAGGED'; REJECTED='REJECTED'
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='reviews')
    author=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='reviews')
    rating=models.PositiveSmallIntegerField()
    title=models.CharField(max_length=160)
    body=models.TextField()
    verified_purchase=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    risk_score=models.FloatField(default=0)
    risk_reasons=models.JSONField(default=list)
    status=models.CharField(max_length=12,choices=Status.choices,default=Status.PENDING)
    class Meta: ordering=['-created_at']
