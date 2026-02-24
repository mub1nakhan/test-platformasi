from django.urls import path
from . import views
urlpatterns = [
    path("", views.index, name="index"),
    path("test/<int:pk>", views.test_detail ,name="detail"),
    path("test/<int:test_id>/solve",views.test_solve,name="solve"),
    path("test/<int:test_id>/submit/", views.submit_test, name="submit_test"),
]

