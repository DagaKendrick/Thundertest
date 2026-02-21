from django.urls import path
from . import views

urlpatterns = [
    path("add/", views.create_message),
    path("messages/", views.get_messages),
    path("message/<int:id>/", views.get_message),
    path("update/<int:id>/", views.update_message),
    path("delete/<int:id>/", views.delete_message),
]