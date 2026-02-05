from django.urls import include, path

from .views import APITestView

urlpatterns = [
    path("health/", include("health_check.urls")),
    path("test/", APITestView.as_view(), name="test"),
]
