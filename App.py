import asyncio
from bleak import BleakScanner

async def scan():
    print("Scanning for BLE devices...")
    devices = await BleakScanner.discover(timeout=8)

    if not devices:
        print("No devices found.")
        return

    for device in devices:
        print(f"{device.name} - {device.address}")

asyncio.run(scan())
