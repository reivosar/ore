from rest_framework.routers import DefaultRouter
from todos.views import TodoViewSet

router = DefaultRouter(trailing_slash=False)
router.register("todo", TodoViewSet)
urlpatterns = router.urls
