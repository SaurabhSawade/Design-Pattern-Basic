class Computer:

    def __init__(self, ram, cpu, gpu, storage, wifi, ports):
        self.ram = ram
        self.cpu = cpu
        self.gpu = gpu
        self.storage = storage
        self.wifi = wifi
        self.ports = ports

    def __str__(self):
        return (
            f"Computer Specifications:\n"
            f"  RAM: {self.ram}\n"
            f"  CPU: {self.cpu}\n"
            f"  GPU: {self.gpu}\n"
            f"  Storage: {self.storage}\n"
            f"  WiFi: {self.wifi}\n"
            f"  Ports: {self.ports}"
        )


class ComputerBuilder:

    def __init__(self, ram, cpu):
        self._ram = ram
        self._cpu = cpu
        self._gpu = None
        self._storage = None
        self._wifi = None
        self._ports = None

    def gpu(self, gpu):
        self._gpu = gpu
        return self

    def storage(self, storage):
        self._storage = storage
        return self

    def wifi(self, wifi):
        self._wifi = wifi
        return self

    def ports(self, ports):
        self._ports = ports
        return self

    def build(self):
        return Computer(
            self._ram,
            self._cpu,
            self._gpu,
            self._storage,
            self._wifi,
            self._ports
        )