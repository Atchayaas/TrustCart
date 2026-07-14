from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, ReviewViewSet, SellerViewSet
router=DefaultRouter()
router.register('products',ProductViewSet)
router.register('reviews',ReviewViewSet)
router.register('sellers',SellerViewSet)
urlpatterns=router.urls
