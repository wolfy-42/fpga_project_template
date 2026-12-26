#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Physical configuration.
#--------------------------------------------------------------------------------------------------


# Bitstream properties
set_property BITSTREAM.GENERAL.COMPRESS TRUE [current_design]

#--------------------------------------
#-- Example constraints
#--------------------------------------

# set_property BITSTREAM.GENERAL.COMPRESS      TRUE [current_design]
# set_property BITSTREAM.CONFIG.CONFIGRATE     33   [current_design]
# set_property CONFIG_VOLTAGE                  3.3  [current_design]
# set_property CFGBVS                          VCCO [current_design]
# set_property BITSTREAM.CONFIG.SPI_32BIT_ADDR YES  [current_design]
# set_property BITSTREAM.CONFIG.SPI_BUSWIDTH   4    [current_design]
# set_property BITSTREAM.CONFIG.SPI_FALL_EDGE  YES  [current_design]

