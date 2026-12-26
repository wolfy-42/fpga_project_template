#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Common project path variables derived from the script location.
#                Sourced by buildproj_runme.tcl after project-specific variables are set.
#--------------------------------------------------------------------------------------------------

#===============================================================================
# Common project path/dir variables
#===============================================================================
set pSCRIPT_PATH        [file normalize [info script]]
set pSCRIPT_DIR         [file dirname $pSCRIPT_PATH]
set pBASE_DIR           [file normalize "${pSCRIPT_DIR}/../.."]

set pRTL_DIR            [file normalize "${pBASE_DIR}/rtl"]
set pBD_DIR             [file normalize "${pBASE_DIR}/bd"]
set pRDL_DIR            [file normalize "${pBASE_DIR}/rdl"]
set pRDL_GEN_DIR        [file normalize "${pRDL_DIR}/generated"]
set pCONSTR_DIR         [file normalize "${pBASE_DIR}/constraints"]

set pIP_DIR             [file normalize "${pBASE_DIR}/ip"]
set pIP_REPOS_DIR       [file normalize "${pBASE_DIR}/ip_repos"]
set pIP_CACHE_DIR       [file normalize "${pBASE_DIR}/ip_cache"]

set pVIVADO_DIR         [file normalize "${pSCRIPT_DIR}/../vivado"]
set pPROJECT_DIR        [file normalize "${pVIVADO_DIR}/${PROJECT_NAME}_${VERSIONSTRING}"]
set pLOADS_DIR          [file normalize "${pSCRIPT_DIR}/../loads"]

set pRESULTS_DIR        [file normalize "${pLOADS_DIR}/${PROJECT_NAME}_${VERSIONSTRING}"]
# Override output destination from environment if provided
if {[info exists ::env(BITSTREAM_FPGA_PATH)] && $::env(BITSTREAM_FPGA_PATH) ne ""} {
    set pRESULTS_DIR [file normalize $::env(BITSTREAM_FPGA_PATH)]
}
