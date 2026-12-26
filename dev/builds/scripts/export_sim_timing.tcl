#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Exporting simulation for timing simulations after PaR with .sdf delays.
#--------------------------------------------------------------------------------------------------

# folder of the compiled Questa simulation libraries, given by the environment variable SIM_LIB_DIR
if {![info exists ::env(SIM_LIB_DIR)]} {
    error "SIM_LIB_DIR is not set: export SIM_LIB_DIR=<folder of the compiled Questa simulation libraries>"
}
set sim_lib_dir $::env(SIM_LIB_DIR)

# the open project (the Makefile passes its .xpr to vivado)
set proj_dir  [get_property DIRECTORY [current_project]]
set proj_name [get_property NAME [current_project]]

set_property target_simulator Questa [current_project]
set_property nl.process_corner fast [get_filesets sim_1]
set_property simulator_language Mixed [current_project]
set_property generate_scripts_only 1 [current_fileset -simset]
set_property compxlib.modelsim_compiled_library_dir $sim_lib_dir [current_project]
launch_simulation -mode post-implementation -type timing


# reset_simulation -simset sim_1 -mode post-implementation -type timing


#############OPTION1########################
# # from vivado -> GUI run sim timing (configs - scripts generation only, Questa)
# set_property target_simulator Questa [current_project]
# set_property compxlib.questa_compiled_library_dir $sim_lib_dir [current_project]
# set_property generate_scripts_only 1 [current_fileset -simset]
# launch_simulation -mode post-implementation -type timing

#############OPTION2########################
# # from vivado -> CLI export sim by opening the implmented design, setting top level
#set_property target_simulator Questa [current_project]
#set_property top top_sim_netlist [get_filesets sim_1]
#export_ip_user_files -no_script -force
#export_simulation  -lib_map_path "$sim_lib_dir" -absolute_path -force -directory "[file dirname $proj_dir]/sim_questa_timing_export" -simulator questa  -ip_user_files_dir "$proj_dir/$proj_name.ip_user_files" -ipstatic_source_dir "$proj_dir/$proj_name.ip_user_files/ipstatic" -use_ip_compiled_libs
# Key options:
#     -simulator questa – target Questa; use xsim, modelsim, vcs, etc., for other tools.
#     -of_objects [get_filesets sim_1] – export script for your simulation fileset (or use [get_ips myip_0] etc.).
#     -directory ... – where the script and project files go.
#     -ip_user_files_dir ... / -ipstatic_source_dir ... – Vivado‑managed IP sources.
#     -lib_map_path ... – path to pre‑compiled simulation libraries (e.g., unisims, unisims_ver).
#     -use_ip_compiled_libs – use Vivado’s pre‑built IP libraries where available.
#     -force – overwrite previous exports.
# To include post‑impl netlist specifically
# If you want scripts for post‑implementation (gate‑level) rather than behavioral:
#     Make sure your simulation fileset is configured to use post‑impl netlist (e.g., via set_property target_simulator Questa and set_property top top_sim_netlist or similar in the sim fileset).
#     Then run export_simulation as above; the generated script will automatically reference the netlist.