import random

# Config
fault_file = "faults/fault_list.txt"
num_faults = 5

# Use the fixed nodes list
nodes = ['A0','A1','A2','A3','B0','B1','B2','B3','Cin','Sum0','Sum1','Sum2','Sum3','Cout']

# Generate random faults
faults = []
for _ in range(num_faults):
    node = random.choice(nodes)
    sa = random.choice(["0", "1"])
    faults.append(f"{node}_sa{sa}")

# Save to file
with open(fault_file, "w") as f:
    for fault in faults:
        f.write(fault + "\n")

print(f"Generated {len(faults)} random faults in {fault_file}")
print("Faults:")
for fault in faults:
    print(" -", fault)
