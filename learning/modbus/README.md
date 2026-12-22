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

## Where Modbus fits

**Modbus** is an Application-layer protocol. It defines what is asked and answered (read registers, write coils). How the bytes travel depends on the variant:

**Modbus TCP**: runs over **TCP/IP** (normally port 502), on Ethernet.
**Modbus RTU**: runs over a serial line **(RS-485/RS-232)**, at the Physical/Data Link level.

## Error handling in `pymodbus` (`response.isError()` vs `try/except`)

`isError()` is a **Pymodbus** response method... Returns `True` when the device has responded with a **Modbus protocol error**.
`try/except` catches exceptions such as a failed connection.


