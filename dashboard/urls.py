from django.urls import path

from dashboard.views import CategoriesStatsView, OrderByDayView, OrderByHourView, OrderByMonthView, OrderByWeekView, OrderByYearView, OrderSummaryByMonthView, \
    OrdersStatsView, ProductsStatsView, SalesStatsView, \
        SuppliersStatsView, SaleYearView, SaleMonthView, \
            SaleDayView, SaleWeekView, SaleHourView



urlpatterns = [
    path('dashboard/categories', CategoriesStatsView.as_view(), name='categories_stats'),
    path('dashboard/products', ProductsStatsView.as_view(), name='products_stats'),
    path('dashboard/suppliers', SuppliersStatsView.as_view(), name='suppliers_stats'),
    path('dashboard/orders', OrdersStatsView.as_view(), name='orders_stats'),
    path('dashboard/sales', SalesStatsView.as_view(), name='sales_stats'),

    path('dashboard/year_sale', SaleYearView.as_view(), name='sales_year_stats'),
    path('dashboard/month_sale', SaleMonthView.as_view(), name='sales_month_stats'),
    path('dashboard/week_sale', SaleWeekView.as_view(), name='sales_week_stats'),
    path('dashboard/day_sale', SaleDayView.as_view(), name='sales_day_stats'),
    path('dashboard/hour_sale', SaleHourView.as_view(), name='sales_hour_stats'),

    path('dashboard/year_order', OrderByYearView.as_view(), name='orders_year_stats'),
    path('dashboard/month_order', OrderByMonthView.as_view(), name='orders_month_stats'),
    path('dashboard/week_order', OrderByWeekView.as_view(), name='orders_week_stats'),
    path('dashboard/day_order', OrderByDayView.as_view(), name='orders_day_stats'),
    path('dashboard/hour_order', OrderByHourView.as_view(), name='orders_hour_stats'),
    path('dashboard/month_summary_order/<str:filtered>/', OrderSummaryByMonthView.as_view(), name='orders_summary_stats'),
]