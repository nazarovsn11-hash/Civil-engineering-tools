def calculate_foundation(length, width, thickness):
    concrete_volume = length * width * thickness
    armature_weight = concrete_volume * 30 
    return concrete_volume, armature_weight

print("--- CIVIL ENGINEERING CALCULATOR ---")
concrete, armature = calculate_foundation(12.0, 10.0, 0.3)
print(f"Concrete volume: {concrete} m3")
print(f"Armature weight: {armature} kg")
