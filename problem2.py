def parse_settings(config_lines):
    new_dict = {}
    for line in config_lines:
        try:
            parts = line.split(':')
            if len(parts) != 2:
                raise IndexError
            value = int(parts[1])
           
            if value < 0 or value > 100:
                raise ValueError ("Out of range")
        except IndexError:
            print(f"Format error in: {parts[0]}")
        except ValueError as e:
            print(f"Invalid value in: {parts[0]}: {parts[1]} ({e})")
        else:
            new_dict[parts[0]] = value 
    return new_dict

configs = [
    "volume:80",          # Valid
    "brightness:120",     # Invalid Range
    "difficulty:hard",    # Invalid Type
    "mute",               # Invalid Format (no colon)
    "contrast:50"         # Valid
]
settings = parse_settings(configs)
print(f"Loaded Settings: {settings}")        