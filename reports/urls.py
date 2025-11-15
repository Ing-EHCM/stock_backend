from django.urls import path, include

from rest_framework.routers import DefaultRouter

from reports.views import BestSellingCategoryView, BestSellingProductView, ProfitCostRevenueView, ReportsOverviewView


urlpatterns = [
    path('reports/best_selling_category/', BestSellingCategoryView.as_view(), name='best_selling_category'),
    path('reports/best_selling_product/', BestSellingProductView.as_view(), name='best_selling_product'),
    path('reports/reports_overview/', ReportsOverviewView.as_view(), name='reports_overview'),
    path('reports/profit_revenue/', ProfitCostRevenueView.as_view(), name='profit_revenue'),
]