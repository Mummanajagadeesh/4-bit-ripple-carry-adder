`timescale 1ns/1ps

module tb_ripple_carry_adder;
    reg [3:0] A, B;
    reg Cin;
    wire [3:0] Sum;
    wire Cout;

    ripple_carry_adder_4bit RCA(A, B, Cin, Sum, Cout);

    initial begin
        $dumpfile("wave/ripple_carry_adder.vcd");
        $dumpvars(0, tb_ripple_carry_adder);

        $display("Time |   A    B   Cin ||   Sum   Cout");
        $display("--------------------------------------");

        // Exhaustive test for 4-bit adder
        for (integer i = 0; i < 16; i = i + 1) begin
            for (integer j = 0; j < 16; j = j + 1) begin
                for (integer k = 0; k < 2; k = k + 1) begin
                    A = i; B = j; Cin = k;
                    #5;
                    $display("%4t | %4b %4b   %1b   ||  %4b     %1b",
                             $time, A, B, Cin, Sum, Cout);
                end
            end
        end

        $finish;
    end
endmodule
