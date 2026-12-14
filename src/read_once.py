from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("127.0.0.1", port=5020)
client.connect()
response = client .read_holding_registers(0, count=12, device_id=1)
client.close()

registers = response.registers
print("Raw register values:", registers)