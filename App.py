import asyncio
from bleak import BleakScanner

async def scan():
    print("Scanning for BLE devices nearby... (8 seconds)")
    
    devices = await BleakScanner.discover(timeout=8)

    if not devices:
        print("No BLE devices found. Make sure your devices are nearby and discoverable.")
        return

    print("\nDevices found:")
    for device in devices:
        name = device.name if device.name else "Unknown Device"
        print(f"{name} - {device.address}")

asyncio.run(scan())
