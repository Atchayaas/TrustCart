from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from reviews.models import Seller, Product, Review
from reviews.risk import assess_review

class Command(BaseCommand):
    help = 'Creates a small TrustCart demo dataset.'
    def handle(self, *args, **kwargs):
        user, _ = get_user_model().objects.get_or_create(username='demo', defaults={'email':'demo@trustcart.local'})
        user.set_password('demo12345'); user.save()
        seller, _ = Seller.objects.get_or_create(name='Northwind Electronics')
        product, _ = Product.objects.get_or_create(name='Orbit Noise Cancelling Headphones', seller=seller, defaults={'category':'Electronics','price':'129.99'})
        samples=[('Amazing quality','Great sound and very comfortable for work calls.',True,5),('Amazing quality','Great sound and very comfortable for work calls.',False,5),('Waste of money','Perfect product, love it and would buy again.',False,1)]
        for title, body, verified, rating in samples:
            review, created=Review.objects.get_or_create(product=product,author=user,title=title,defaults={'body':body,'verified_purchase':verified,'rating':rating})
            if created:
                review.risk_score, review.risk_reasons=assess_review(review)
                review.status='FLAGGED' if review.risk_score >= .4 else 'PENDING'; review.save()
        self.stdout.write(self.style.SUCCESS('Demo user: demo / demo12345'))
