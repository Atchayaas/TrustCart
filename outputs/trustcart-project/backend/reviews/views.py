from django.db.models import Avg, Count
from rest_framework import filters, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Product, Review, Seller
from .serializers import ProductSerializer, ReviewSerializer, SellerSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset=Product.objects.select_related('seller')
    serializer_class=ProductSerializer
class SellerViewSet(viewsets.ReadOnlyModelViewSet):
    queryset=Seller.objects.all()
    serializer_class=SellerSerializer
class ReviewViewSet(viewsets.ModelViewSet):
    queryset=Review.objects.select_related('author','product').all()
    serializer_class=ReviewSerializer
    filter_backends=[filters.SearchFilter, filters.OrderingFilter]
    search_fields=['title','body','product__name']; ordering_fields=['risk_score','created_at']
    permission_classes=[permissions.IsAuthenticated]
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        qs=Review.objects.all(); total=qs.count(); flagged=qs.filter(status='FLAGGED').count()
        return Response({'total_reviews':total,'flagged_reviews':flagged,'flag_rate':round(flagged/total*100,1) if total else 0,'avg_risk':qs.aggregate(value=Avg('risk_score'))['value'] or 0,'by_status':list(qs.values('status').annotate(count=Count('id'))),'high_risk':ReviewSerializer(qs.filter(risk_score__gte=.4)[:5],many=True).data})
    @action(detail=True, methods=['post'])
    def moderate(self, request, pk=None):
        review=self.get_object(); status=request.data.get('status')
        if status not in Review.Status.values: return Response({'detail':'Invalid status'},status=400)
        review.status=status; review.save(update_fields=['status'])
        return Response(self.get_serializer(review).data)
