print("Device Status Report")
print("---------------------")
# Device Status Monitor
device_status = {"router": "online", "switch": "offline", "server": "online", "printer": "offline"}

# Print the status of each device
for device, status in device_status.items():
    if status == "online":
        print(f"{device.capitalize()} is online and operating normally.")
    else:
        print(f"{device.capitalize()} is OFFLINE. Please check the connection.")