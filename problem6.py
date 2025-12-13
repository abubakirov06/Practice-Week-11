def process_commands(device_db, command_list):
    for dvice in command_list:
        device = dvice.split(':')
        try:
            if len(device) != 3:
                raise ValueError('Invalid commmand format (expected ID:ACTION:VALUE)')
            id = device[0]
            action = device[1]
            value = device[2]
            if id not in device_db:
                raise KeyError(f"Unknown device ID '{id}'")
            if action != 'SET':
                raise ValueError(f"Unsupported action '{action}'")
            try:
                value = int(value)
            except ValueError:
                ...
            if not isinstance(value, int):
                raise ValueError(f"Value '{value}' must be an integer")
            min_range = device_db[id]["range"][0]
            max_range = device_db[id]["range"][1]
            if value < min_range or value > max_range:
                raise ValueError(f'Value {value} outside allowed range {min_range}-{max_range}')
        except (ValueError, KeyError) as e:
            print(f"Skipping command '{dvice}': {e}")
        else:
            device_db[id]['value'] = value
            print(f"Success: Updated {id} to {value}")

cmds = [
    "LIGHT_LIVING:SET:100",    # Valid
    "LIGHT_LIVING:SET:200",    # Out of range
    "THERMOSTAT:COOL:20",      # Invalid Action
    "GARAGE_DOOR:SET:1",       # Unknown Device
    "DOOR_LOCK:SET:OPEN",      # Invalid Value Type
    "bad_format_command"       # Bad Format
]
devices = {
    "LIGHT_LIVING": {"type": "dimmer", "value": 50, "range": (0, 100)},
    "THERMOSTAT":   {"type": "temp",   "value": 22, "range": (15, 30)},
    "DOOR_LOCK":    {"type": "binary", "value": 0,  "range": (0, 1)} # 0=Locked, 1=Unlocked
}
print("\n--- Processing Smart Home Commands ---")
process_commands(devices, cmds)
print(f"\nFinal State: {devices}\n")