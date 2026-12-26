#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Compile simulation libraries before running simulations.
#                Requires Vivado 2025.2 and QuestaSim 2025.2 paths/license to be set.
#--------------------------------------------------------------------------------------------------

# folder of the compiled Questa simulation libraries, given by the environment variable SIM_LIB_DIR
if {![info exists ::env(SIM_LIB_DIR)]} {
    error "SIM_LIB_DIR is not set: export SIM_LIB_DIR=<folder of the compiled Questa simulation libraries>"
}
set sim_lib_dir $::env(SIM_LIB_DIR)

# to properly compile the simlibs run this script from vivado 2025.2 and make sure questasim 2025.2 paths are also set
# alternatively use the Vivado GUI to perform the same

compile_simlib -simulator questa -simulator_exec_path {/export/ssd_2025/Mentor/Questa-Sim-2025.2/questasim/bin} -family all -language all -library all -dir "$sim_lib_dir" -verbose 

