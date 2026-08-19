import json
import os

def generate_config():
    if not os.path.exists("devices.json"):
        print("Error: devices.json not found! Run 'python -m tinytuya wizard' first.")
        return

    # 1. Load all devices from the wizard's output
    with open("devices.json", "r") as f:
        cloud_devices = json.load(f)

    light_config = []
    
    # Add any names (or partial names) from your Tuya app that you DO NOT want on DMX
    IGNORE_LIST = ["dehumidifier", "LampPlug", "Plug"]

    for dev in cloud_devices:
        name = dev.get("name", "Unknown")
        
        # Skip devices in the ignore list
        if any(ignore in name for ignore in IGNORE_LIST):
            print(f"Skipping excluded device: {name}")
            continue

        device_id = dev.get("id")
        local_key = dev.get("key")
        ip = dev.get("ip")
        
        # Tuya wizard sometimes stores version as a string or float, default to 3.3
        version = dev.get("version", 3.3) 

        # If a light dropped the UDP scan during the wizard, it might lack an IP
        if not ip:
            print(f"WARNING: No IP address found for {name}. It will be added as 'MISSING_IP'.")
            ip = "MISSING_IP"

        entry = {
            "name": name,
            "ip": ip,
            "id": device_id,
            "local_key": local_key,
            "version": float(version) if version else 3.3,
            "dmx_start": 0 # We will assign this after sorting
        }
        
        light_config.append(entry)

    # 2. Sort the lights alphabetically (e.g., row1_1, row1_2) to ensure DMX channels stay consistent
    light_config = sorted(light_config, key=lambda x: x["name"])

    # 3. Assign sequential DMX channels
    current_dmx = 400 # starting dmx value
    for light in light_config:
        light["dmx_start"] = current_dmx
        current_dmx += 5

    # 4. Write to the final JSON file
    with open("light_config.json", "w") as f:
        json.dump(light_config, f, indent=4)

    print(f"\nSuccess! Generated config for {len(light_config)} lights from devices.json.")
    print("Saved to 'light_config.json'.")

if __name__ == "__main__":
    generate_config()