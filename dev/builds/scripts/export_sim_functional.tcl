#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Exporting simulation for functional RTL simulation.
#--------------------------------------------------------------------------------------------------

# folder of the compiled Questa simulation libraries, given by the environment variable SIM_LIB_DIR
if {![info exists ::env(SIM_LIB_DIR)]} {
    error "SIM_LIB_DIR is not set: export SIM_LIB_DIR=<folder of the compiled Questa simulation libraries>"
}
set sim_lib_dir $::env(SIM_LIB_DIR)

# the open project (the Makefile passes its .xpr to vivado)
set proj_dir  [get_property DIRECTORY [current_project]]
set proj_name [get_property NAME [current_project]]



# export_ip_user_files -no_script -force
# # export_simulation  -lib_map_path "$sim_lib_dir" -absolute_path -export_source_files -force -directory "[file dirname $proj_dir]/export_sim_functiional" -simulator questa  -ip_user_files_dir "$proj_dir/$proj_name.ip_user_files" -ipstatic_source_dir "$proj_dir/$proj_name.ip_user_files/ipstatic" -use_ip_compiled_libs
# export_simulation  -lib_map_path "$sim_lib_dir" -absolute_path -force -directory "[file dirname $proj_dir]/sim_questa_func_export" -simulator questa  -ip_user_files_dir "$proj_dir/$proj_name.ip_user_files" -ipstatic_source_dir "$proj_dir/$proj_name.ip_user_files/ipstatic" -use_ip_compiled_libs

export_ip_user_files -no_script -force
# export_simulation  -lib_map_path "$sim_lib_dir" -absolute_path -force -directory "[file dirname $proj_dir]/sim_questa_func_export" -simulator questa  -ip_user_files_dir "$proj_dir/$proj_name.ip_user_files" -ipstatic_source_dir "$proj_dir/$proj_name.ip_user_files/ipstatic" -use_ip_compiled_libs
export_simulation  -lib_map_path "$sim_lib_dir" -absolute_path -force -directory "[file dirname $proj_dir]/sim_questa_func_export" -simulator questa  -ip_user_files_dir "$proj_dir/$proj_name.ip_user_files" -ipstatic_source_dir "$proj_dir/$proj_name.ip_user_files/ipstatic" -use_ip_compiled_libs
