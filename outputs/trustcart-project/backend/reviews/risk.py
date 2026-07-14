from datetime import timedelta
from django.utils import timezone
from .models import Review

def assess_review(review):
    reasons, score = [], 0.0
    text = f'{review.title} {review.body}'.lower().strip()
    if Review.objects.filter(product=review.product, body__iexact=review.body).exclude(pk=review.pk).exists():
        score += .45; reasons.append('Text closely matches another review for this product')
    recent = Review.objects.filter(author=review.author, created_at__gte=timezone.now()-timedelta(hours=24)).exclude(pk=review.pk).count()
    if recent >= 3: score += .25; reasons.append('High review activity in the last 24 hours')
    negative = sum(w in text for w in ['bad','worst','broken','refund','scam'])
    positive = sum(w in text for w in ['great','excellent','perfect','love','best'])
    if (review.rating == 5 and negative) or (review.rating == 1 and positive):
        score += .30; reasons.append('Rating and review sentiment appear inconsistent')
    if not review.verified_purchase: score += .12; reasons.append('Purchase could not be verified')
    if len(review.body.split()) < 5: score += .10; reasons.append('Review contains unusually little detail')
    return min(round(score, 2), 1.0), reasons
