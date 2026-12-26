#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Physical floorplan placement constraints.
#--------------------------------------------------------------------------------------------------

# data 0 carry chain - get_cells *CARRY8_inst* -hier
# set_property LOC SLICE_X49Y60 [get_cells core_inst/carry8_primitive_inst0/CARRY8_inst0]
# set_property LOC SLICE_X49Y61 [get_cells core_inst/carry8_primitive_inst0/CARRY8_inst1]

# set_property LOC SLICE_X49Y200 [get_cells core_inst/carry8_primitive_inst0/generate_loop_instances[0].CARRY8_inst]
# set_property LOC SLICE_X49Y201 [get_cells core_inst/carry8_primitive_inst0/generate_loop_instances[1].CARRY8_inst]

#--------------------------------------
#-- Example constraints
#--------------------------------------

# set_property CLOCK_DEDICATED_ROUTE FALSE [get_nets user_spi_slave_spi_sclk_IBUF]
# set_property KEEP_HIERARCHY true [get_cells -hierarchical NIDRU -filter {NAME =~ */sdi_ch*/*}]

