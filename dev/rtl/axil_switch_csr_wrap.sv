//--------------------------------------------------------------------------------------------------
//
// SPDX-License-Identifier: Apache-2.0 OR MIT
//
// Project      : FPGA Project Template
// Author       : wolfy-42
// Created      : 2026-11-08
//--------------------------------------------------------------------------------------------------
// Description  : Wrapper for the axil_switch_csr AXI Switch IP (dev/ip/axil_switch_csr.tcl, 1 x 4
//                AXI4-Lite): maps the IP's flat ports to axil_if interfaces, one subordinate port
//                from_cpu_bd_axil_if (driven by the block design) and an array of 4 manager ports
//                from_cpu_switch_axil_if[0..3] (driven by the switch, = IP M00..M03). The IP's
//                protocol-checker outputs (aresetn_out, pc_asserted, pc_status) are not used.
//--------------------------------------------------------------------------------------------------
// Address map
//   The block design passes the PS window 0xA000_0000 - 0xA007_FFFF (512 KB) to
//   from_cpu_bd_axil_if. The switch decodes the full 32-bit address (ranges set in
//   dev/ip/axil_switch_csr.tcl, CONFIG.M0x_SEG00_BASE_ADDR / _HIGH_ADDR) and forwards it unchanged
//   (no address re-mapping; an address outside all ranges gets a DECERR response and reaches no
//   port - AMD PG453 AXI Switch, "Address Decode"); each subordinate decodes the low 16 bits as
//   its register offset.
//
//   | Offset in window | Address range             | Size  | IP port | Wrapper port               | Connected to (core.sv)  |
//   |------------------|---------------------------|-------|---------|----------------------------|-------------------------|
//   | 0x0_0000         | 0xA000_0000 - 0xA000_FFFF | 64 KB | -       | -                          | unmapped: DECERR        |
//   | 0x1_0000         | 0xA001_0000 - 0xA001_FFFF | 64 KB | M00     | from_cpu_switch_axil_if[0] | core_revision_csr       |
//   | 0x2_0000         | 0xA002_0000 - 0xA002_FFFF | 64 KB | M01     | from_cpu_switch_axil_if[1] | axil_dummy_subordinate  |
//   | 0x3_0000         | 0xA003_0000 - 0xA003_FFFF | 64 KB | M02     | from_cpu_switch_axil_if[2] | axil_dummy_subordinate  |
//   | 0x4_0000         | 0xA004_0000 - 0xA004_FFFF | 64 KB | M03     | from_cpu_switch_axil_if[3] | axil_dummy_subordinate  |
//   | 0x5_0000         | 0xA005_0000 - 0xA007_FFFF | 192KB | -       | -                          | unmapped: DECERR        |
//
//   Keep this table, the IP script and the full-chip documentation map
//   (dev/rdl/fpga_top_address_map_documentation_csr/...) in step when a range changes.
//
// Access responses
//   | Access                                                  | Response                            |
//   |---------------------------------------------------------|-------------------------------------|
//   | valid register, 0xA001_0000 - 0xA001_0038               | OKAY, normal read/write             |
//   | unused offset in the core's 64 KB,                      | OKAY, read = 0x0000_0000,           |
//   | 0xA001_003C - 0xA001_FFFF                               | write ignored                       |
//   | write to a read-only core register (e.g. MODULE_NAME_0) | OKAY, write ignored                 |
//   | placeholder ranges, 0xA002_0000 - 0xA004_FFFF           | OKAY, read = 0xDEADBEEF,            |
//   |                                                         | write ignored                       |
//   | outside all switch ranges (unmapped parts of the window)| DECERR from the switch              |
//
//   The core's register block decodes all 16 offset bits exactly (no aliasing).
//   By default it never returns an AXI error: unused offsets and writes to read-only registers
//   get OKAY (see the table above). To get an AXI error response (SLVERR) instead, add these
//   PeakRDL-regblock flags to OPTS in dev/rdl/build_rdl.py and re-run make rdl:
//     --err-if-bad-addr   SLVERR for an access to an offset with no register
//     --err-if-bad-rw     SLVERR for a write to a read-only register or a read of a write-only
//                         register
//   Neither flag is set today.
//--------------------------------------------------------------------------------------------------

`default_nettype none

module axil_switch_csr_wrap #(
    parameter int NUM_MI = 4    // switch manager ports; must match the IP (NUM_MI 4 in dev/ip/axil_switch_csr.tcl)
) (
    input  wire             aclk   ,
    input  wire             aresetn,
    axil_if.subordinate     from_cpu_bd_axil_if                  ,  // driven by the block design (CPU requests)
    axil_if.manager         from_cpu_switch_axil_if [NUM_MI]        // driven by the switch, [i] = IP port M0i
);

// The port connections below are written out for the IP's 4 manager ports
if (NUM_MI != 4) begin : g_check_num_mi
    $error("axil_switch_csr_wrap: NUM_MI = %0d, but the axil_switch_csr IP has 4 manager ports", NUM_MI);
end

axil_switch_csr axil_switch_csr_inst (
    .aclk               (aclk   ),
    .aresetn            (aresetn),
    .aresetn_out        (),
    .pc_asserted        (),
    .pc_status          (),

    .s00_axi_awaddr     (from_cpu_bd_axil_if.awaddr ), .s00_axi_awprot  (from_cpu_bd_axil_if.awprot ), .s00_axi_awvalid (from_cpu_bd_axil_if.awvalid), .s00_axi_awready (from_cpu_bd_axil_if.awready),
    .s00_axi_wdata      (from_cpu_bd_axil_if.wdata  ), .s00_axi_wstrb   (from_cpu_bd_axil_if.wstrb  ), .s00_axi_wvalid  (from_cpu_bd_axil_if.wvalid ), .s00_axi_wready  (from_cpu_bd_axil_if.wready ),
    .s00_axi_bresp      (from_cpu_bd_axil_if.bresp  ), .s00_axi_bvalid  (from_cpu_bd_axil_if.bvalid ), .s00_axi_bready  (from_cpu_bd_axil_if.bready ),
    .s00_axi_araddr     (from_cpu_bd_axil_if.araddr ), .s00_axi_arprot  (from_cpu_bd_axil_if.arprot ), .s00_axi_arvalid (from_cpu_bd_axil_if.arvalid), .s00_axi_arready (from_cpu_bd_axil_if.arready),
    .s00_axi_rdata      (from_cpu_bd_axil_if.rdata  ), .s00_axi_rresp   (from_cpu_bd_axil_if.rresp  ), .s00_axi_rvalid  (from_cpu_bd_axil_if.rvalid ), .s00_axi_rready  (from_cpu_bd_axil_if.rready ),

    .m00_axi_awaddr     (from_cpu_switch_axil_if[0].awaddr), .m00_axi_awprot  (from_cpu_switch_axil_if[0].awprot), .m00_axi_awvalid (from_cpu_switch_axil_if[0].awvalid), .m00_axi_awready (from_cpu_switch_axil_if[0].awready),
    .m00_axi_wdata      (from_cpu_switch_axil_if[0].wdata ), .m00_axi_wstrb   (from_cpu_switch_axil_if[0].wstrb ), .m00_axi_wvalid  (from_cpu_switch_axil_if[0].wvalid ), .m00_axi_wready  (from_cpu_switch_axil_if[0].wready ),
    .m00_axi_bresp      (from_cpu_switch_axil_if[0].bresp ), .m00_axi_bvalid  (from_cpu_switch_axil_if[0].bvalid), .m00_axi_bready  (from_cpu_switch_axil_if[0].bready ),
    .m00_axi_araddr     (from_cpu_switch_axil_if[0].araddr), .m00_axi_arprot  (from_cpu_switch_axil_if[0].arprot), .m00_axi_arvalid (from_cpu_switch_axil_if[0].arvalid), .m00_axi_arready (from_cpu_switch_axil_if[0].arready),
    .m00_axi_rdata      (from_cpu_switch_axil_if[0].rdata ), .m00_axi_rresp   (from_cpu_switch_axil_if[0].rresp ), .m00_axi_rvalid  (from_cpu_switch_axil_if[0].rvalid ), .m00_axi_rready  (from_cpu_switch_axil_if[0].rready ),

    .m01_axi_awaddr     (from_cpu_switch_axil_if[1].awaddr), .m01_axi_awprot  (from_cpu_switch_axil_if[1].awprot), .m01_axi_awvalid (from_cpu_switch_axil_if[1].awvalid), .m01_axi_awready (from_cpu_switch_axil_if[1].awready),
    .m01_axi_wdata      (from_cpu_switch_axil_if[1].wdata ), .m01_axi_wstrb   (from_cpu_switch_axil_if[1].wstrb ), .m01_axi_wvalid  (from_cpu_switch_axil_if[1].wvalid ), .m01_axi_wready  (from_cpu_switch_axil_if[1].wready ),
    .m01_axi_bresp      (from_cpu_switch_axil_if[1].bresp ), .m01_axi_bvalid  (from_cpu_switch_axil_if[1].bvalid), .m01_axi_bready  (from_cpu_switch_axil_if[1].bready ),
    .m01_axi_araddr     (from_cpu_switch_axil_if[1].araddr), .m01_axi_arprot  (from_cpu_switch_axil_if[1].arprot), .m01_axi_arvalid (from_cpu_switch_axil_if[1].arvalid), .m01_axi_arready (from_cpu_switch_axil_if[1].arready),
    .m01_axi_rdata      (from_cpu_switch_axil_if[1].rdata ), .m01_axi_rresp   (from_cpu_switch_axil_if[1].rresp ), .m01_axi_rvalid  (from_cpu_switch_axil_if[1].rvalid ), .m01_axi_rready  (from_cpu_switch_axil_if[1].rready ),

    .m02_axi_awaddr     (from_cpu_switch_axil_if[2].awaddr), .m02_axi_awprot  (from_cpu_switch_axil_if[2].awprot), .m02_axi_awvalid (from_cpu_switch_axil_if[2].awvalid), .m02_axi_awready (from_cpu_switch_axil_if[2].awready),
    .m02_axi_wdata      (from_cpu_switch_axil_if[2].wdata ), .m02_axi_wstrb   (from_cpu_switch_axil_if[2].wstrb ), .m02_axi_wvalid  (from_cpu_switch_axil_if[2].wvalid ), .m02_axi_wready  (from_cpu_switch_axil_if[2].wready ),
    .m02_axi_bresp      (from_cpu_switch_axil_if[2].bresp ), .m02_axi_bvalid  (from_cpu_switch_axil_if[2].bvalid), .m02_axi_bready  (from_cpu_switch_axil_if[2].bready ),
    .m02_axi_araddr     (from_cpu_switch_axil_if[2].araddr), .m02_axi_arprot  (from_cpu_switch_axil_if[2].arprot), .m02_axi_arvalid (from_cpu_switch_axil_if[2].arvalid), .m02_axi_arready (from_cpu_switch_axil_if[2].arready),
    .m02_axi_rdata      (from_cpu_switch_axil_if[2].rdata ), .m02_axi_rresp   (from_cpu_switch_axil_if[2].rresp ), .m02_axi_rvalid  (from_cpu_switch_axil_if[2].rvalid ), .m02_axi_rready  (from_cpu_switch_axil_if[2].rready ),

    .m03_axi_awaddr     (from_cpu_switch_axil_if[3].awaddr), .m03_axi_awprot  (from_cpu_switch_axil_if[3].awprot), .m03_axi_awvalid (from_cpu_switch_axil_if[3].awvalid), .m03_axi_awready (from_cpu_switch_axil_if[3].awready),
    .m03_axi_wdata      (from_cpu_switch_axil_if[3].wdata ), .m03_axi_wstrb   (from_cpu_switch_axil_if[3].wstrb ), .m03_axi_wvalid  (from_cpu_switch_axil_if[3].wvalid ), .m03_axi_wready  (from_cpu_switch_axil_if[3].wready ),
    .m03_axi_bresp      (from_cpu_switch_axil_if[3].bresp ), .m03_axi_bvalid  (from_cpu_switch_axil_if[3].bvalid), .m03_axi_bready  (from_cpu_switch_axil_if[3].bready ),
    .m03_axi_araddr     (from_cpu_switch_axil_if[3].araddr), .m03_axi_arprot  (from_cpu_switch_axil_if[3].arprot), .m03_axi_arvalid (from_cpu_switch_axil_if[3].arvalid), .m03_axi_arready (from_cpu_switch_axil_if[3].arready),
    .m03_axi_rdata      (from_cpu_switch_axil_if[3].rdata ), .m03_axi_rresp   (from_cpu_switch_axil_if[3].rresp ), .m03_axi_rvalid  (from_cpu_switch_axil_if[3].rvalid ), .m03_axi_rready  (from_cpu_switch_axil_if[3].rready )
);

endmodule

`default_nettype wire
