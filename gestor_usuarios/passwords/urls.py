# passwords/urls.py
from django.urls import path
from . import views

app_name = "passwords"

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("add_password/", views.add_password, name="add_password"),
    path("edit/<int:pk>/", views.edit_password, name="edit_password"),
    path("delete/<int:pk>/", views.delete_password, name="delete_password"),
    path("list/", views.list_passwords, name="list_passwords"),
    path("verify/<int:pk>/", views.verify_identity, name="verify_identity"),
    path("<int:pk>/", views.show_password, name="show_password"),
]