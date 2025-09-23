# Compile and simulate Verilog with Icarus Verilog
exec iverilog -o wave/ripple_carry_adder.vvp rtl/ripple_carry_adder_faulty.v tb/tb_ripple_carry_adder.v
exec vvp wave/ripple_carry_adder.vvp >&@stdout

# Launch GTKWave
# exec gtkwave wave/ripple_carry_adder.vcd &
