//--------------------------------------------------------------------------------------------------
//
// SPDX-License-Identifier: Apache-2.0 OR MIT
//
// Project      : FPGA Project Template
// Author       : wolfy-42
// Created      : 2026-10-13
//--------------------------------------------------------------------------------------------------
// Description  : FPGA top level. All I/O ports and PHY IP - instantiates core module
//--------------------------------------------------------------------------------------------------

`default_nettype none

module fpga_top;

core core_inst ();

endmodule

`default_nettype wire
