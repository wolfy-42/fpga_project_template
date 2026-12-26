#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Timing exceptions constraints (multicycle paths, false paths) - avoid these if
#                possible.
#--------------------------------------------------------------------------------------------------


#--------------------------------------
#-- Example constraints
#--------------------------------------
# set_multicycle_path -setup 2 -from [get_pins -hierarchical {SUM_reg[*]/C} -filter {NAME =~ */NIDRU/*}] \
#    -to [get_pins -hierarchical {integr_pres_reg[*]/D} -filter {NAME =~ */NIDRU/*}]
# set_multicycle_path -hold  1 -from [get_pins -hierarchical {SUM_reg[*]/C} -filter {NAME =~ */NIDRU/*}] \
#    -to [get_pins -hierarchical {integr_pres_reg[*]/D} -filter {NAME =~ */NIDRU/*}]


# set_false_path -from [get_pins -hierarchical Dual.gpio_Data_Out_reg[24]/C -filter {NAME =~ *fzetton_fmc_gpio*}] \
#    -to [get_pins -hierarchical refclk_stable_ss_reg[0]/D]