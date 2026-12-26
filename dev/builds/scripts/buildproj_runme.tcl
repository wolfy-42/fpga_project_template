#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Vivado FPGA project build script (Vivado 2025.2). Source with Vivado to
#                create/build the project.
#--------------------------------------------------------------------------------------------------

# Stage 1 - common functions -----------------------------------------------------------------------
source buildproj_lib_common.tcl
# Stage 2 - Vivado functions -----------------------------------------------------------------------
source buildproj_lib_vivado.tcl

# Stage 3 - project variables ----------------------------------------------------------------------
# project (directory) name
set PROJECT_NAME "proj_example_zcu102"
# version number (32-bit hex)
# set VERSIONSTRING "260523"
set VERSIONSTRING [clock format [clock seconds] -format "%y%m%d%H%M"]
# Part/Board info for XCU102 FPGA part - always needed to be set explicitly
set PART_NAME "xczu9eg-ffvb1156-2-i"
# set PART_NAME "xczu19eg-ffvc1760-2-e"

set BOARD_NAME ""
set BOARD_CONNECTIONS ""
# top level rtl file/module name (blank for BD top level)
# set TOP_NAME "projexample_top"
set TOP_NAME "fpga_top"

# options (any order): "-tclargs nobuild" only creates the project without launching runs;
# "-tclargs rdl" first writes new build values (date/time, git hash, Jenkins number) and
# regenerates the RDL outputs (make build does this with make rdl_refresh before Vivado instead)
set NOBUILD_ARG [expr {[lsearch -exact $argv "nobuild"] >= 0}]
set RDL_ARG     [expr {[lsearch -exact $argv "rdl"] >= 0}]
# Vivado target language for IPs
set TARGET_LANGUAGE "Verilog"
# set to "shared" to allow vivado to save and reuse generated IPs (in ../ip_cache) for faster resynthesis across projects.
# set to "off" to disable
set USE_IP_CACHE "shared"
# Max number of parallel jobs (runs) allowed in synthesis/implementation.
set MAX_JOBS 8
# Max number of threads per job.
set MAX_THREADS 8

# Stage 4 - paths ----------------------------------------------------------------------------------
source buildproj_lib_paths.tcl

# Stage 5 - create project -------------------------------------------------------------------------
proj_create_project

# Stage 6 - add sources ----------------------------------------------------------------------------
proj_add_sources

# Stage 7 - project properties ---------------------------------------------------------------------
proj_set_properties

# Stage 8 - creation completed ---------------------------------------------------------------------
proj_creation_completed

# Stage 9 - build (skipped with nobuild) -----------------------------------------------------------
if {$NOBUILD_ARG == 0} {
    # Stage 9.1 - synth/impl/bitstream -------------------------------------------------------------
    proj_par_run

    # Stage 9.2 - post-PAR exports -----------------------------------------------------------------
    proj_postpar_exports

    # Stage 9.3 - copy outputs ---------------------------------------------------------------------
    proj_postpar_copy_outputproducts

    # Stage 9.4 - check status ---------------------------------------------------------------------
    proj_postpar_check_status
}
