from django.urls import path
from . import views

urlpatterns = [

    path("", views.get_all_product, name = "get_all_product"),
    path("<int:id_product>/", views.get_product_by_id, name = "get_product_by_id"),
    path("create_product/", views.create_product, name = "create_product"),
    path("update_product/<int:id_product>/", views.update_product, name = "update_product"),
    path("delete_product/<int:id_product>/", views.delete_product, name = "delete_product"),

    path("", views.get_all_product_category, name = "get_all_product_category"),
    path("<int:id_category>/", views.get_product_category_by_id, name = "get_product_category_by_id"),
    path("create_product_category/", views.create_product_category, name = "create_product_category"),
    path("update_product_category/<int:id_category>/", views.update_product_category, name = "update_product_category"),
    path("delete_product_category/<int:id_category>/", views.delete_product_category, name = "delete_product_category"),
]