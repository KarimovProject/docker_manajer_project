from django.urls import path
from .views import ContainerListView, StressTestView, SystemStatsView 

urlpatterns = [
    path('list/', ContainerListView.as_view(), name='container-list'),
    path('stress/', StressTestView.as_view(), name='stress-test'),
    path('stats/', SystemStatsView.as_view(), name='system-stats'),
]