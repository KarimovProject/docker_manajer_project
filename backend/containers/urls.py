from django.urls import path
# SystemStatsView ni ro'yxatga qo'shish esdan chiqmasin:
from .views import ContainerListView, StressTestView, SystemStatsView 

urlpatterns = [
    path('list/', ContainerListView.as_view(), name='container-list'),
    path('stress/', StressTestView.as_view(), name='stress-test'),
    path('stats/', SystemStatsView.as_view(), name='system-stats'), # Monitoring uchun yo'l
]