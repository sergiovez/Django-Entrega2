from rest_framework.routers import DefaultRouter
from .api_views import TaskListViewSet

router = DefaultRouter()
router.register(r'tasklists', TaskListViewSet)

urlpatterns = router.urls
