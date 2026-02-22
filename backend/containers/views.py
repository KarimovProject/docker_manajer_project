from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import DockerService

class ContainerListView(APIView):
    def get(self, request):
        service = DockerService()
        return Response(service.get_all_containers())

    def post(self, request):
        """Yangi konteyner yaratish"""
        service = DockerService()
        container_id = service.run_test_container()
        return Response({"message": "Konteyner ishga tushdi", "id": container_id}, status=status.HTTP_201_CREATED)

    def delete(self, request):
        """Barcha test konteynerlarini to'xtatish"""
        service = DockerService()
        service.stop_all_containers()
        return Response({"message": "Barcha test konteynerlari o'chirildi"}, status=status.HTTP_204_NO_CONTENT)

class StressTestView(APIView):
    def post(self, request):
        service = DockerService()
        container_id = service.run_stress_test()
        if container_id:
            return Response({"message": "Stress test boshlandi (30s)", "id": container_id})
        return Response({"error": "Xatolik yuz berdi"}, status=400)
class SystemStatsView(APIView):
    def get(self, request):
        service = DockerService()
        # Biz yaratgan 'get_system_stats' metodini chaqiramiz
        data = service.get_system_stats()
        return Response(data)