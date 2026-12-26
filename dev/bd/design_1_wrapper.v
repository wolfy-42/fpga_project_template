//Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
//Copyright 2022-2025 Advanced Micro Devices, Inc. All Rights Reserved.
//--------------------------------------------------------------------------------
//Tool Version: Vivado v.2025.2 (lin64) Build 6299465 Fri Nov 14 12:34:56 MST 2025
//Date        : Sun Nov  8 21:36:10 2026
//Host        : <hostname> running 64-bit Red Hat Enterprise Linux release 8.10 (Ootpa)
//Command     : generate_target design_1_wrapper.bd
//Design      : design_1_wrapper
//Purpose     : IP block netlist
//--------------------------------------------------------------------------------
`timescale 1 ps / 1 ps

module design_1_wrapper
   (SC_M00_AXI_araddr,
    SC_M00_AXI_arprot,
    SC_M00_AXI_arready,
    SC_M00_AXI_arvalid,
    SC_M00_AXI_awaddr,
    SC_M00_AXI_awprot,
    SC_M00_AXI_awready,
    SC_M00_AXI_awvalid,
    SC_M00_AXI_bready,
    SC_M00_AXI_bresp,
    SC_M00_AXI_bvalid,
    SC_M00_AXI_rdata,
    SC_M00_AXI_rready,
    SC_M00_AXI_rresp,
    SC_M00_AXI_rvalid,
    SC_M00_AXI_wdata,
    SC_M00_AXI_wready,
    SC_M00_AXI_wstrb,
    SC_M00_AXI_wvalid,
    interconnect_aresetn,
    peripheral_aresetn,
    peripheral_reset,
    pl_clk0);
  output [31:0]SC_M00_AXI_araddr;
  output [2:0]SC_M00_AXI_arprot;
  input SC_M00_AXI_arready;
  output SC_M00_AXI_arvalid;
  output [31:0]SC_M00_AXI_awaddr;
  output [2:0]SC_M00_AXI_awprot;
  input SC_M00_AXI_awready;
  output SC_M00_AXI_awvalid;
  output SC_M00_AXI_bready;
  input [1:0]SC_M00_AXI_bresp;
  input SC_M00_AXI_bvalid;
  input [31:0]SC_M00_AXI_rdata;
  output SC_M00_AXI_rready;
  input [1:0]SC_M00_AXI_rresp;
  input SC_M00_AXI_rvalid;
  output [31:0]SC_M00_AXI_wdata;
  input SC_M00_AXI_wready;
  output [3:0]SC_M00_AXI_wstrb;
  output SC_M00_AXI_wvalid;
  output [0:0]interconnect_aresetn;
  output [0:0]peripheral_aresetn;
  output [0:0]peripheral_reset;
  output pl_clk0;

  wire [31:0]SC_M00_AXI_araddr;
  wire [2:0]SC_M00_AXI_arprot;
  wire SC_M00_AXI_arready;
  wire SC_M00_AXI_arvalid;
  wire [31:0]SC_M00_AXI_awaddr;
  wire [2:0]SC_M00_AXI_awprot;
  wire SC_M00_AXI_awready;
  wire SC_M00_AXI_awvalid;
  wire SC_M00_AXI_bready;
  wire [1:0]SC_M00_AXI_bresp;
  wire SC_M00_AXI_bvalid;
  wire [31:0]SC_M00_AXI_rdata;
  wire SC_M00_AXI_rready;
  wire [1:0]SC_M00_AXI_rresp;
  wire SC_M00_AXI_rvalid;
  wire [31:0]SC_M00_AXI_wdata;
  wire SC_M00_AXI_wready;
  wire [3:0]SC_M00_AXI_wstrb;
  wire SC_M00_AXI_wvalid;
  wire [0:0]interconnect_aresetn;
  wire [0:0]peripheral_aresetn;
  wire [0:0]peripheral_reset;
  wire pl_clk0;

  design_1 design_1_i
       (.SC_M00_AXI_araddr(SC_M00_AXI_araddr),
        .SC_M00_AXI_arprot(SC_M00_AXI_arprot),
        .SC_M00_AXI_arready(SC_M00_AXI_arready),
        .SC_M00_AXI_arvalid(SC_M00_AXI_arvalid),
        .SC_M00_AXI_awaddr(SC_M00_AXI_awaddr),
        .SC_M00_AXI_awprot(SC_M00_AXI_awprot),
        .SC_M00_AXI_awready(SC_M00_AXI_awready),
        .SC_M00_AXI_awvalid(SC_M00_AXI_awvalid),
        .SC_M00_AXI_bready(SC_M00_AXI_bready),
        .SC_M00_AXI_bresp(SC_M00_AXI_bresp),
        .SC_M00_AXI_bvalid(SC_M00_AXI_bvalid),
        .SC_M00_AXI_rdata(SC_M00_AXI_rdata),
        .SC_M00_AXI_rready(SC_M00_AXI_rready),
        .SC_M00_AXI_rresp(SC_M00_AXI_rresp),
        .SC_M00_AXI_rvalid(SC_M00_AXI_rvalid),
        .SC_M00_AXI_wdata(SC_M00_AXI_wdata),
        .SC_M00_AXI_wready(SC_M00_AXI_wready),
        .SC_M00_AXI_wstrb(SC_M00_AXI_wstrb),
        .SC_M00_AXI_wvalid(SC_M00_AXI_wvalid),
        .interconnect_aresetn(interconnect_aresetn),
        .peripheral_aresetn(peripheral_aresetn),
        .peripheral_reset(peripheral_reset),
        .pl_clk0(pl_clk0));
endmodule
