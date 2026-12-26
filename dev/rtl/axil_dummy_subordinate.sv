//--------------------------------------------------------------------------------------------------
//
// SPDX-License-Identifier: Apache-2.0 OR MIT
//
// Project      : FPGA Project Template
// Author       : wolfy-42
// Created      : 2026-11-08
//--------------------------------------------------------------------------------------------------
// Description  : AXI4-Lite placeholder subordinate for unused interconnect ports. Accepts every
//                write (data ignored, BRESP OKAY) and every read (RDATA = READ_DATA, default
//                0xDEADBEEF, RRESP OKAY). A write is accepted when its address and data are both
//                valid; one write and one read can be outstanding at a time.
//--------------------------------------------------------------------------------------------------

`default_nettype none

module axil_dummy_subordinate #(
    parameter logic [31:0] READ_DATA = 32'hDEADBEEF
) (
    input  wire             aclk   ,
    input  wire             aresetn,
    axil_if.subordinate     from_cpu_switch_axil_if
);

// -----------------------------------------------------------------------------
// Declarations
// -----------------------------------------------------------------------------
localparam logic [1:0] RESP_OKAY = 2'b00;

logic   bvalid;
logic   rvalid;
logic   wr_accept;
logic   rd_accept;

// -----------------------------------------------------------------------------
// Code
// -----------------------------------------------------------------------------

// Write: accept address and data together when no response is pending
assign wr_accept                       = from_cpu_switch_axil_if.awvalid && from_cpu_switch_axil_if.wvalid && !bvalid;
assign from_cpu_switch_axil_if.awready = wr_accept;
assign from_cpu_switch_axil_if.wready  = wr_accept;
assign from_cpu_switch_axil_if.bresp   = RESP_OKAY;
assign from_cpu_switch_axil_if.bvalid  = bvalid;

always_ff @(posedge aclk) begin
    if (!aresetn) begin
        bvalid <= 1'b0;
    end else begin
        if (wr_accept) begin
            bvalid <= 1'b1;
        end else if (from_cpu_switch_axil_if.bready) begin
            bvalid <= 1'b0;
        end
    end
end

// Read: accept the address when no read data is pending, return READ_DATA
assign rd_accept                       = from_cpu_switch_axil_if.arvalid && !rvalid;
assign from_cpu_switch_axil_if.arready = !rvalid;
assign from_cpu_switch_axil_if.rdata   = READ_DATA;
assign from_cpu_switch_axil_if.rresp   = RESP_OKAY;
assign from_cpu_switch_axil_if.rvalid  = rvalid;

always_ff @(posedge aclk) begin
    if (!aresetn) begin
        rvalid <= 1'b0;
    end else begin
        if (rd_accept) begin
            rvalid <= 1'b1;
        end else if (from_cpu_switch_axil_if.rready) begin
            rvalid <= 1'b0;
        end
    end
end

endmodule

`default_nettype wire
