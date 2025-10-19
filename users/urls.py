from django.urls import path
from . import views

urlpatterns = [
    path("", views.get_all_users, name= "get_all_users"),
    path("get_user_by_id/<int:id>/", views.get_user_by_id, name= "get_user_by_id"),
    path("register", views.create_user, name= "create_user"),
    path("update_user/<int:id>", views.update_user, name= "update_user"),
    path("delete_user/<int:id>", views.delete_user, name= "delete_user"),
    path("login", views.login, name= "login"),
]