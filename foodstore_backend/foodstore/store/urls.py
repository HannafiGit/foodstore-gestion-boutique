from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    # Dashboard stats
    path('stats/', views.DashboardStatsView.as_view(), name='stats'),
]
