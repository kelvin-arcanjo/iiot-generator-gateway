# Modbus Learning Log

## Progress

- [x] What Modbus is and where it is used

## 1. What is Modbus?

**Modbus** is an **open communication protocol** that connects electronic devices
in industrial automation, building management and SCADA networks. A **master**
(a PLC or a computer) reads and writes data on **slave** devices such as
sensors, drives and meters.

## 2. How devices connect

| Variant | Medium | Used for |
|---|---|---|
| Modbus RTU | Serial (RS-485 / RS-232) | Devices in the field |
| Modbus ASCII | Serial | Older systems |
| Modbus TCP | Ethernet (TCP/IP) | Modern networks, **my simulator** |

## ISO Model vs TCP/IP

![ISO Model vs TCP/IP](images/isomodevstcpip.png)