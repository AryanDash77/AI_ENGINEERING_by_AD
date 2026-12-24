models = {"8B": 8e9, "70B": 70e9, "400B": 400e9}

for name, params in models.items():
    gb_16bit = params*2 / 1e9
    gb_4bit = params*0.5 / 1e9
    print(f"{name:5} 16-bit: {gb_16bit:4.0f} GB   4-bit: {gb_4bit:4.0f} GB")

