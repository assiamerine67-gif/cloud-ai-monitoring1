import random
from database import insert_metrics

class CloudServer:

    def __init__(self, id):
        self.id = id
        self.cpu = 0
        self.memory = 0
        self.network = 0
        self.state = "ACTIVE"
        self.failure_probability = 0.1

    def simulate_load(self):
        if self.state != "FAILED":
            self.cpu = min(100, self.cpu + random.randint(0, 30))
            self.memory = min(100, self.memory + random.randint(0, 20))
            self.network = min(100, self.network + random.randint(0, 10))

    def introduce_degradation(self):
        if self.cpu > 80 and self.state != "FAILED":
            self.state = "DEGRADED"

    def check_failure(self):
        if random.random() < self.failure_probability:
            self.state = "FAILED"

    def save(self):
        insert_metrics(self.id, self.cpu, self.memory, self.network, self.state)


class EnvironmentServer:

    def __init__(self):
        self.servers = []

    def add_server(self, server):
        self.servers.append(server)

    def simulate(self):
        for server in self.servers:
            server.simulate_load()
            server.introduce_degradation()
            server.check_failure()
            server.save()


if __name__ == "__main__":
    env = EnvironmentServer()

    env.add_server(CloudServer(1))
    env.add_server(CloudServer(2))
    env.add_server(CloudServer(3))

    for i in range(100):  # Générer plus de données pour ML
        print("Cycle", i+1)
        env.simulate()