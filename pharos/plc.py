from pymodbus import ModbusException
from pymodbus.client import ModbusSerialClient


class PLC:
    def __init__(self, rs232_port):
        self.online = False
        self.rs232_port = rs232_port
        self.client = ModbusSerialClient(self.rs232_port, baudrate=57600, parity="N", timeout=0.5, retries=0)

    def is_online(self) -> bool:
        """Return True if the PLC answers a Modbus read."""
        try:
            response = self.client.read_holding_registers(2, count=1, device_id=1)
            self.online = not response.isError()
        except ModbusException:
            self.online = False

        return self.online
