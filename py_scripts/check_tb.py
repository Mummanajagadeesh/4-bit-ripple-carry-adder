import subprocess
import re

# Paths
rtl_file = "rtl/ripple_carry_adder.v"
tb_file = "tb/tb_ripple_carry_adder.v"
out_vvp = "wave/ripple_carry_adder.vvp"

# Step 1: Compile with iverilog
print("Compiling Verilog...")
subprocess.run(["iverilog", "-o", out_vvp, rtl_file, tb_file], check=True)

# Step 2: Run simulation with vvp and capture output
print("▶ Running simulation...")
proc = subprocess.run(["vvp", out_vvp], capture_output=True, text=True)

# Step 3: Parse output lines (from $display in TB)
pattern = re.compile(r"(\d+)\s+\|\s+([01]{4})\s+([01]{4})\s+([01])\s+\|\|\s+([01]{4})\s+([01])")

errors = 0
total = 0
ok_cases = []
err_cases = []

for line in proc.stdout.splitlines():
    match = pattern.search(line)
    if match:
        time = int(match.group(1))
        A = int(match.group(2), 2)
        B = int(match.group(3), 2)
        Cin = int(match.group(4))
        Sum = int(match.group(5), 2)
        Cout = int(match.group(6))

        expected = A + B + Cin
        exp_sum = expected % 16
        exp_cout = expected // 16

        total += 1
        if Sum == exp_sum and Cout == exp_cout:
            ok_cases.append((A, B, Cin, Sum, Cout))
        else:
            err_cases.append((A, B, Cin, Sum, Cout, exp_sum, exp_cout))
            errors += 1

# Final report
print("\nVerification Complete")
print(f"   Total Cases   : {total}")
print(f"   Errors Found  : {errors}")
print(f"   Correct Cases : {total - errors}")

# if errors > 0:
#     print("\nFaulty Cases:")
#     for (A, B, Cin, Sum, Cout, exp_sum, exp_cout) in err_cases:
#         print(f"   A={A:2d}, B={B:2d}, Cin={Cin} → "
#               f"Got (Sum={Sum:2d}, Cout={Cout}), "
#               f"Expected (Sum={exp_sum:2d}, Cout={exp_cout})")
