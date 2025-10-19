
from django.urls import path

from . import views

urlpatterns = [
    path('', views.get_all_suppliers, name = 'get_all_suppliers'),
    path('<int:id_supplier>', views.get_suppliers_by_id, name = 'get_suppliers_by_id'),
    path('create_supplier', views.create_supplier, name = 'create_supplier'),
    path('update_supplier/<int:id_supplier>', views.update_supplier, name = 'update_supplier'),
    path('delete_supplier/<int:id_supplier>', views.delete_supplier, name = 'delete_supplier'),
    
]