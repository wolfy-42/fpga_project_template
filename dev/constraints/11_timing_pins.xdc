#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : External timing constraints - typically input/output delay and phase offset type
#                constraints.
#--------------------------------------------------------------------------------------------------

# # TODO fix this
# set_input_delay -clock [get_clocks sys_clk 0] [get_ports {i_data_p[71:0]}]





#--------------------------------------
#-- Example constraints
#--------------------------------------
#

# set_input_delay -clock sys_clk -max 0.05 [get_ports i_data0_p]
# set_input_delay -clock sys_clk -min -0.05 [get_ports i_data0_p]

