#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Makefile commands (run from dev/builds/scripts):
#                - Use Vivado 2025.2 and QuestaSim 2025.2 (MODULE below, change accordingly)
#                - make (all)                -> loads the tool modules and opens a shell with them
#                - make build                -> runs make rdl_refresh, then Vivado batch: creates the
#                                               project, runs synth/impl/bitstream, archives outputs
#                                               to dev/builds/loads
#                - make build_gui            -> Vivado GUI: creates the project only (nobuild) with the
#                                               committed RDL outputs; a build started from the GUI
#                                               does not archive outputs
#                - make gui                  -> opens the newest existing project in the GUI
#                - make rdl_refresh          -> writes new build values (date/time, git hash, Jenkins
#                                               BUILD_NUMBER) with tclsh and regenerates the RDL
#                                               outputs (make rdl in dev/rdl); only make build runs it,
#                                               so other targets cause no changes in dev/rdl
#                - make compile_simlib       -> compiles the simulation libraries for QuestaSim
#                                               (compile_simlib / export_sim_*: set the environment variable
#                                               SIM_LIB_DIR to the folder of the compiled libraries)
#                - make export_sim_functional-> exports the newest project for RTL functional sim
#                - make export_sim_timing    -> exports the newest project for timing sim (after PAR)
#                - make clean                -> removes this design's projects and Vivado logs
#                The project folder is dev/builds/vivado/<PROJECT_NAME>_<YYMMDDHHMM> (version is the
#                build time, see buildproj_runme.tcl); gui/export_sim_* use the newest one, or the
#                one given with PROJECT_XPR=<path to .xpr>.
#--------------------------------------------------------------------------------------------------


BUILD_TCL_SCRIPT=buildproj_runme.tcl
MODULE=xilinx/vivado/2025.2
MODULE+=mentor/questa/2025.2
MODULE+=peakrdl
MODULE+=licenses/all

# must match PROJECT_NAME in buildproj_runme.tcl
PROJECT_NAME = proj_example_zcu102
VIVADO_DIR   = ../vivado
# newest project of this design (folder names end in YYMMDDHHMM, so they sort by time)
PROJECT_XPR ?= $(lastword $(sort $(wildcard $(VIVADO_DIR)/$(PROJECT_NAME)_*/$(PROJECT_NAME).xpr)))

.PHONY: all load_tools build build_gui gui rdl_refresh compile_simlib export_sim_functional export_sim_timing clean check_project

all: load_tools


load_tools:
	module load ${MODULE} && $$SHELL

# new build values and RDL outputs first, then create the project (in project mode) and run the
# build, in CLI/batch mode
build: rdl_refresh
	vivado -mode batch -source ${BUILD_TCL_SCRIPT}

# create the project (in project mode) in GUI mode, without running the build
build_gui:
	vivado -source ${BUILD_TCL_SCRIPT} -tclargs nobuild

# open the newest already created project (in project mode) in the GUI
gui: check_project
	vivado -mode gui $(PROJECT_XPR)

# write new build values into the RDL value files (tclsh, no Vivado needed), then generate the RDL
# outputs (needs the peakrdl venv from dev/tools/peakrdl); make build runs it first
rdl_refresh:
	echo "source buildproj_lib_core_revision_csr_refresh.tcl; core_revision_csr_refresh ../../rdl/modules" | tclsh
	$(MAKE) -C ../../rdl rdl

# compile the simulation libraries before running simulations (output folder set in compile_simlib.tcl)
compile_simlib:
	vivado -mode batch -source compile_simlib.tcl

# export RTL functional simulation - WARNING: make sure the project has been created
export_sim_functional: check_project
	vivado -mode batch -source export_sim_functional.tcl $(PROJECT_XPR)

# export implemented timing simulation with delays - WARNING: make sure the project has completed PAR
export_sim_timing: check_project
	vivado -mode batch -source export_sim_timing.tcl $(PROJECT_XPR)

# stop with a clear message when no project exists yet
check_project:
	@test -n "$(PROJECT_XPR)" && test -f "$(PROJECT_XPR)" || { echo "ERROR: no $(PROJECT_NAME) project in $(VIVADO_DIR) - run make build or make build_gui first, or set PROJECT_XPR=<path to .xpr>"; exit 1; }

# remove this design's projects and the Vivado logs/journals/temp files in this folder
clean:
	rm -rf $(VIVADO_DIR)/$(PROJECT_NAME)_*
	rm -rf ./vivado*.jou
	rm -rf ./vivado*.log
	rm -rf ./.Xil*
