import os

# Config
rtl_file = "rtl/ripple_carry_adder.v"
fault_file = "faults/fault_list.txt"
faulty_file = "rtl/ripple_carry_adder_faulty.v"

# Read faults
with open(fault_file, "r") as f:
    faults = [line.strip() for line in f if line.strip()]

if not faults:
    raise ValueError("No faults found in fault_list.txt")

# Map fault names to Verilog signals
signal_map = {
    "A0": "A[0]",
    "A1": "A[1]",
    "A2": "A[2]",
    "A3": "A[3]",
    "B0": "B[0]",
    "B1": "B[1]",
    "B2": "B[2]",
    "B3": "B[3]",
    "Cin": "Cin",
    "Sum0": "Sum[0]",
    "Sum1": "Sum[1]",
    "Sum2": "Sum[2]",
    "Sum3": "Sum[3]",
    "Cout": "Cout",
}

# Read RTL source
with open(rtl_file, "r") as f:
    lines = f.readlines()

# Inject force block before `endmodule` of ripple_carry_adder_4bit
new_lines = []
inside_rca = False

for line in lines:
    new_lines.append(line)
    if line.strip().startswith("module ripple_carry_adder_4bit"):
        inside_rca = True
    if inside_rca and line.strip().startswith("endmodule"):
        # Insert initial block just before endmodule
        new_lines.insert(
            -1,
            "    initial begin\n"
        )
        for fault in faults:
            node, sa = fault.split("_sa")
            if node in signal_map:
                new_lines.insert(
                    -1,
                    f"        force {signal_map[node]} = 1'b{sa};\n"
                )
        new_lines.insert(
            -1,
            "    end\n"
        )
        inside_rca = False  # only modify first matching module

# Write out faulty version
with open(faulty_file, "w") as f:
    f.writelines(new_lines)

print(f"Injected {len(faults)} faults into {faulty_file}")
