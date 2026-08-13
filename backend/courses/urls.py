from rest_framework.routers import DefaultRouter
from .views import SubjectViewSet, ChapterViewSet, TopicViewSet

router = DefaultRouter()

router.register("subjects", SubjectViewSet, basename="subject")
router.register("chapters", ChapterViewSet, basename="chapter")
router.register("topics", TopicViewSet, basename="topic")

urlpatterns = router.urls