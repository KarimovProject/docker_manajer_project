import docker
import time  # 'time' moduli qo'shildi
import sys
import psutil  # Yangi import

class DockerService:
    def __init__(self):
        try:
            self.client = docker.DockerClient(base_url='npipe:////./pipe/docker_engine')
            self.client.ping()
        except Exception:
            try:
                self.client = docker.from_env()
                self.client.ping()
            except Exception as e:
                self.client = None
                print(f"DOCKER ERROR: {e}", file=sys.stderr)

    def get_all_containers(self):
        if not self.client: return []
        try:
            containers = self.client.containers.list(all=True)
            return [{"id": c.short_id, "name": c.name, "status": c.status} for c in containers]
        except Exception:
            return []

    def run_test_container(self):
        if not self.client: return None
        try:
            name = f"sentinel_node_{int(time.time())}"
            container = self.client.containers.run(
                "nginx:alpine",
                detach=True,
                name=name,
                mem_limit="128m"
            )
            return container.short_id
        except Exception as e:
            print(f"RUN ERROR: {e}")
            return None

    def stop_all_containers(self):
        """Barcha yaratilgan test konteynerlarini to'xtatish"""
        if not self.client: return
        try:
            for container in self.client.containers.list():
                # Bizning loyihaga tegishli konteynerlarni tozalaymiz
                if any(x in container.name for x in ["sentinel_node", "stress_test"]):
                    container.stop()
                    container.remove()
            print("Barcha konteynerlar tozalandi.")
        except Exception as e:
            print(f"STOP ERROR: {e}")

    def run_stress_test(self, timeout=30):
        """Intel Core Ultra 7 protsessorini 100% yuklash"""
        if not self.client: return None
        try:
            # Yangi va zamonaviy 'stress-ng' obrazidan foydalanamiz
            container = self.client.containers.run(
                "alexeiled/stress-ng",
                f"--cpu 16 --timeout {timeout}s", # 16 ta yadro uchun
                detach=True,
                name=f"stress_test_{int(time.time())}",
                remove=True # Test tugagach o'zini o'chiradi
            )
            return container.short_id
        except Exception as e:
            # Xatoni terminalga aniq chiqarish
            print(f"STRESS ERROR: {e}", file=sys.stderr)
            return None


    def get_system_stats(self):
        """Protsessor va RAM holatini olish"""
        return {
            "cpu_usage": psutil.cpu_percent(interval=1),
            "ram_usage": psutil.virtual_memory().percent,
            "container_count": len(self.get_all_containers())
        }