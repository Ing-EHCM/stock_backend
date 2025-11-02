from django.urls import path

from dashboard.views import CategoriesStatsView, OrdersStatsView, ProductsStatsView, SalesStatsView, SuppliersStatsView



urlpatterns = [
    path('dashboard/categories', CategoriesStatsView.as_view(), name='categories_stats'),
    path('dashboard/products', ProductsStatsView.as_view(), name='products_stats'),
    path('dashboard/suppliers', SuppliersStatsView.as_view(), name='suppliers_stats'),
    path('dashboard/orders', OrdersStatsView.as_view(), name='orders_stats'),
    path('dashboard/sales', SalesStatsView.as_view(), name='sales_stats'),
]