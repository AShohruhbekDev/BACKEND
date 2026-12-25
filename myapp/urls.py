from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import FieldViewSet, RankingViewSet, UniversityViewSet

router = DefaultRouter()
router.register("universities", UniversityViewSet, basename="university")
router.register("fields", FieldViewSet, basename="field")
router.register("rankings", RankingViewSet, basename="ranking")

urlpatterns = [
    path("", include(router.urls)),
]
