models = {
    "Dense 47B": (47,47),
    "Mixtral 8x7B": (47,13)
}

for name, (total, active) in models.items():
    memory_gb = total*0.5
    used = active/total*100
    print(f"{name:13} memory: {memory_gb:.1f} GB   active: {used:.0f}%")

