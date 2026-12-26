#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Debug (ILA) related constraints.
#--------------------------------------------------------------------------------------------------

#--------------------------------------
#-- Example constraints
#--------------------------------------

# connect_debug_port dbg_hub/clk [get_nets {hdmi4k_i/microblaze_ss/clk_200m_bufg/U0/BUFG_O[0]}]

# set_property C_CLK_INPUT_FREQ_HZ 300000000 [get_debug_cores dbg_hub]
# set_property C_ENABLE_CLK_DIVIDER false [get_debug_cores dbg_hub]
# set_property C_USER_SCAN_CHAIN 1 [get_debug_cores dbg_hub]
# connect_debug_port dbg_hub/clk [get_nets sys_clk]