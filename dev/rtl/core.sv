//--------------------------------------------------------------------------------------------------
//
// SPDX-License-Identifier: Apache-2.0 OR MIT
//
// Project      : FPGA Project Template
// Author       : wolfy-42
// Created      : 2026-10-13
//--------------------------------------------------------------------------------------------------
// Description  : Core module. No I/O ports. Instantiates the block design (design_1_wrapper) and
//                the AXI4-Lite register interconnect in RTL:
//                design_1 SC_M00_AXI (PS address window 0xA0000000, 512 KB) -> axil_switch_csr
//                (AXI Switch IP, 1 x 4, via axil_switch_csr_wrap) ->
//                  M00 0xA0010000 (64 KB): core_revision_csr
//                  M01 0xA0020000 (64 KB): axil_dummy_subordinate (placeholder)
//                  M02 0xA0030000 (64 KB): axil_dummy_subordinate (placeholder)
//                  M03 0xA0040000 (64 KB): axil_dummy_subordinate (placeholder)
//                Other addresses in the window get a decode error from the switch.
//                AXI4-Lite connections use the axil_if interface. All logic runs on system_clk
//                (BD pl_clk0, 100 MHz) with system_reset_n (BD peripheral_aresetn); the switch uses
//                system_interconnect_reset_n (BD interconnect_aresetn).
//                core_revision_csr interrupt inputs are tied to 0 and its irq output is not
//                connected yet.
//--------------------------------------------------------------------------------------------------

`default_nettype none

module core;

// -----------------------------------------------------------------------------
// Declarations
// -----------------------------------------------------------------------------
localparam int NUM_MI = 4;      // switch manager ports: 0 = core_revision_csr, 1..3 = placeholders

wire            system_clk;             // design_1 pl_clk0 (100 MHz)
wire [0:0]      system_reset_n;         // design_1 peripheral_aresetn (active low, sync to system_clk)
wire [0:0]      system_interconnect_reset_n;    // design_1 interconnect_aresetn (active low, sync to system_clk, released 16 clocks before system_reset_n)

axil_if         from_cpu_bd_axil_if ();                 // block design SC_M00_AXI -> switch S00
axil_if         from_cpu_switch_axil_if [NUM_MI] ();    // switch M00..M03 -> subordinates

core_revision_csr_if    core_revision_csr_if ();        // core_revision_csr hardware signals (to_cpu / from_cpu)

localparam int CLK_FREQ_HZ = 100_000_000;               // system_clk frequency, sets the 1-second tick
localparam int TICK_CNT_W  = (CLK_FREQ_HZ > 1) ? $clog2(CLK_FREQ_HZ) : 1;

logic [TICK_CNT_W-1:0]  tick_cnt;
logic                   tick_1s;
logic [31:0]            irq_in;                         // interrupt inputs, active high, sync to system_clk
logic                   irq;                            // interrupt output, active high (OR of enabled pending bits)

// -----------------------------------------------------------------------------
// Block design
// -----------------------------------------------------------------------------
design_1_wrapper design_1_wrapper_inst (
    .SC_M00_AXI_awaddr  (from_cpu_bd_axil_if.awaddr ), .SC_M00_AXI_awprot (from_cpu_bd_axil_if.awprot ), .SC_M00_AXI_awvalid (from_cpu_bd_axil_if.awvalid), .SC_M00_AXI_awready (from_cpu_bd_axil_if.awready),
    .SC_M00_AXI_wdata   (from_cpu_bd_axil_if.wdata  ), .SC_M00_AXI_wstrb  (from_cpu_bd_axil_if.wstrb  ), .SC_M00_AXI_wvalid  (from_cpu_bd_axil_if.wvalid ), .SC_M00_AXI_wready  (from_cpu_bd_axil_if.wready ),
    .SC_M00_AXI_bresp   (from_cpu_bd_axil_if.bresp  ), .SC_M00_AXI_bvalid (from_cpu_bd_axil_if.bvalid ), .SC_M00_AXI_bready  (from_cpu_bd_axil_if.bready ),
    .SC_M00_AXI_araddr  (from_cpu_bd_axil_if.araddr ), .SC_M00_AXI_arprot (from_cpu_bd_axil_if.arprot ), .SC_M00_AXI_arvalid (from_cpu_bd_axil_if.arvalid), .SC_M00_AXI_arready (from_cpu_bd_axil_if.arready),
    .SC_M00_AXI_rdata   (from_cpu_bd_axil_if.rdata  ), .SC_M00_AXI_rresp  (from_cpu_bd_axil_if.rresp  ), .SC_M00_AXI_rvalid  (from_cpu_bd_axil_if.rvalid ), .SC_M00_AXI_rready  (from_cpu_bd_axil_if.rready ),
    .interconnect_aresetn   (system_interconnect_reset_n),
    .peripheral_aresetn     (system_reset_n),
    .peripheral_reset       (),
    .pl_clk0                (system_clk)
);

// -----------------------------------------------------------------------------
// AXI4-Lite switch (1 x 4)
// -----------------------------------------------------------------------------
axil_switch_csr_wrap #(
    .NUM_MI                     (NUM_MI)
) axil_switch_inst (
    .aclk                       (system_clk),
    .aresetn                    (system_interconnect_reset_n[0]),
    .from_cpu_bd_axil_if        (from_cpu_bd_axil_if),
    .from_cpu_switch_axil_if    (from_cpu_switch_axil_if)
);

// -----------------------------------------------------------------------------
// M00: core revision/control registers (64 KB, 16-bit register address)
// -----------------------------------------------------------------------------
core_revision_csr core_revision_csr_inst (
    .s_axil_aclk                (system_clk),
    .s_axil_aresetn             (system_reset_n[0]),
    .from_cpu_switch_axil_if    (from_cpu_switch_axil_if[0]),
    .core_revision_csr_if       (core_revision_csr_if)
);

// -----------------------------------------------------------------------------
// core_revision_csr hardware logic: drives to_cpu, uses from_cpu
// -----------------------------------------------------------------------------
// 1-second tick: one system_clk cycle pulse every CLK_FREQ_HZ cycles
always_ff @(posedge system_clk) begin
    if (!system_reset_n[0]) begin
        tick_cnt <= '0;
        tick_1s  <= 1'b0;
    end else begin
        if (tick_cnt == TICK_CNT_W'(CLK_FREQ_HZ - 1)) begin
            tick_cnt <= '0;
            tick_1s  <= 1'b1;
        end else begin
            tick_cnt <= tick_cnt + 1'b1;
            tick_1s  <= 1'b0;
        end
    end
end

assign irq_in = 32'h0;      // interrupt inputs not used yet (OI.4.2)

// Interrupt inputs ORed with the software force bits
assign core_revision_csr_if.to_cpu.IRQ_RAW_next      = irq_in | core_revision_csr_if.from_cpu.IRQ_FORCE_value;
assign core_revision_csr_if.to_cpu.IRQ_PENDING_next  = irq_in | core_revision_csr_if.from_cpu.IRQ_FORCE_value;
assign core_revision_csr_if.to_cpu.FPGA_UPTIME_incr  = tick_1s;

assign irq = core_revision_csr_if.from_cpu.IRQ_PENDING_intr;    // not connected yet (OI.4.2)

// -----------------------------------------------------------------------------
// M01..M03: placeholder subordinates (writes ignored, reads return 0xDEADBEEF)
// -----------------------------------------------------------------------------
for (genvar i = 1; i < NUM_MI; i++) begin : g_dummy
    axil_dummy_subordinate axil_dummy_subordinate_inst (
        .aclk                       (system_clk),
        .aresetn                    (system_reset_n[0]),
        .from_cpu_switch_axil_if    (from_cpu_switch_axil_if[i])
    );
end

endmodule

`default_nettype wire
