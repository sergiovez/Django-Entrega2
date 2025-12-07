from rest_framework.routers import DefaultRouter
from .api_views import BoardViewSet

router = DefaultRouter()
router.register(r'boards', BoardViewSet)

urlpatterns = router.urls
