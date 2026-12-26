#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Vivado FPGA project creation library of functions, used by buildproj_runme.tcl.
#                proj_add_sources holds the project source lists (RDL generation, RTL, IP,
#                constraints, BD).
#--------------------------------------------------------------------------------------------------


# Create project -----------------------------------------------------------------------------------
proc proj_create_project {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_create_project is running ......."
    putf $::BLUE_COLOUR ">>buildproj INFO: Creating ${::PROJECT_NAME} project in ${::pVIVADO_DIR}/."
    # if {[file exists ${::pPROJECT_DIR}]} {
        # file delete -force ${::pPROJECT_DIR}
    # }
    create_project ${::PROJECT_NAME} ${::pPROJECT_DIR} -part $::PART_NAME
    if {$::BOARD_NAME != ""} {
        set_property -name "board_part" -value $::BOARD_NAME -objects [current_project]
        if {$::BOARD_CONNECTIONS != ""} {
            set_property board_connections $::BOARD_CONNECTIONS [current_project]
        }
    }

    putf $::BLUE_COLOUR ">>buildproj INFO: proj_create_project is completed ......."
}
# proj_create_project



# Project source files -----------------------------------------------------------------------------
proc proj_add_sources {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_add_sources is running ......."

    # Configure IP cache ---------------------------------------------------------------------------
    config_ip_cache -disable_cache
    if {$::USE_IP_CACHE == "shared"} {
        config_ip_cache -use_cache_location $::pIP_CACHE_DIR
    }

    # Change target language -----------------------------------------------------------------------
    if {[info exists ::TARGET_LANGUAGE]} {
        set_property target_language $::TARGET_LANGUAGE [current_project]
    }

    # Add custom IP repos --------------------------------------------------------------------------
    set_property ip_repo_paths $::pIP_REPOS_DIR [current_project]
    update_ip_catalog

    # Write the build values as RDL reset values and generate the RDL outputs ----------------------
    # (only with "-tclargs rdl"; "make build" does this before Vivado with "make rdl_refresh")
    if {$::RDL_ARG == 1} {
        # write the one-line RDL value files (build date/time, git hash, Jenkins number)
        # next to core_revision_csr_rdl.rdl, which includes them as the register reset values
        source $::pSCRIPT_DIR/buildproj_lib_core_revision_csr_refresh.tcl
        core_revision_csr_refresh $::pRDL_DIR/modules

        # regenerate the RDL outputs (RTL, headers, documentation) with the peakrdl venv installed
        # by dev/tools/peakrdl
        if {[catch {exec make -C $::pRDL_DIR rdl 2>@1} result]} {
            putf $::RED_COLOUR ">>buildproj ERROR: make rdl failed:\n$result"
            error "RDL generation failed - run the peakrdl install in dev/tools/peakrdl first"
        }
        putf $::BLUE_COLOUR ">>buildproj INFO: RDL build values written and RDL outputs generated."
    } else {
        putf $::BLUE_COLOUR ">>buildproj INFO: RDL not regenerated - using the outputs in dev/rdl/generated."
    }

    # Add RTL source files -------------------------------------------------------------------------
    # Use "add_files" to directly reference the source files.
    # Use "import_files -flat" to make a local project copy in ${pPROJECT_DIR}/${PROJECT_NAME}.srcs/sources_1/imports.
    # import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/${::TOP_NAME}.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/fpga_top.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/core.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/core_revision_csr.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/core_revision_csr_if.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/axil_if.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/axil_switch_csr_wrap.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRTL_DIR}/axil_dummy_subordinate.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRDL_GEN_DIR}/rtl/core_revision_csr_rdl.sv"
    import_files -flat -fileset sources_1 -norecurse "${::pRDL_GEN_DIR}/rtl/core_revision_csr_rdl_pkg.sv"
    

    import_files -flat -fileset sources_1 -norecurse "${::pBD_DIR}/design_1_wrapper.v"
    putf $::BLUE_COLOUR ">>buildproj INFO: RTL sources added."

    # Add IP source files --------------------------------------------------------------------------
    # Generate IPs from tcl scripts, one block per IP (script name = IP module name)
    # (To create/update these scripts, use following command: "write_ip_tcl -no_ip_version -show_defaults -force [get_ips <ip_name>] <filepath>")

    # axil_switch_csr - AXI Switch for the CSR register blocks
    source              "${::pIP_DIR}/axil_switch_csr.tcl"
    generate_target all [get_ips "axil_switch_csr"]
    putf $::BLUE_COLOUR ">>buildproj INFO: IP axil_switch_csr added to project."

    # Add constraints source files -----------------------------------------------------------------
    # Use "add_files" to directly reference the source files.
    # Use "import_files -flat" to make a local project copy in ${pPROJECT_DIR}/${PROJECT_NAME}.srcs/constrs_1/imports.
    # Note: Constraint files are processed in this specified order.
    add_files -fileset constrs_1 -norecurse [list \
        "${::pCONSTR_DIR}/10_timing_clocks.xdc" \
        "${::pCONSTR_DIR}/11_timing_pins.xdc" \
        "${::pCONSTR_DIR}/12_timing_exceptions.xdc" \
        "${::pCONSTR_DIR}/20_physical_pins.xdc" \
        "${::pCONSTR_DIR}/21_physical_floorplan.xdc" \
        "${::pCONSTR_DIR}/30_debug.xdc" \
        "${::pCONSTR_DIR}/40_config.xdc" \
        "${::pCONSTR_DIR}/50_vivado_written.xdc" \
    ]
    # Set a target file for Vivado to write constraints to. Likely to get messed up.
    set_property target_constrs_file [get_files "50_vivado_written.xdc"] [current_fileset -constrset]

    set_property USED_IN {implementation} [get_files "11_timing_pins.xdc"]
    set_property USED_IN {implementation} [get_files "20_physical_pins.xdc"]
    set_property USED_IN {implementation} [get_files "21_physical_floorplan.xdc"]

    # scoped constraint file
    # set_property SCOPED_TO_REF example_ip [get_files "example_ip.xdc"]
    putf $::BLUE_COLOUR ">>buildproj INFO: Constraint sources added."

    # Add IPI Block Diagrams -----------------------------------------------------------------------
    # Generate BDs from tcl scripts, one block per BD. WARNING: the BD name and the TCL file must
    # have the same name
    # (To create/update these scripts, open the Block Design and use following command: "write_bd_tcl -no_ip_version -force <filepath>")

    # design_1 - Zynq UltraScale+ PS, SmartConnect, reset; AXI4-Lite port SC_M00_AXI
    source              "${::pBD_DIR}/design_1.tcl"
    reset_target all    [get_files "${::pPROJECT_DIR}/${::PROJECT_NAME}.srcs/sources_1/bd/design_1/design_1.bd"]
    generate_target all [get_files "${::pPROJECT_DIR}/${::PROJECT_NAME}.srcs/sources_1/bd/design_1/design_1.bd"]
    create_ip_run       [get_files "${::pPROJECT_DIR}/${::PROJECT_NAME}.srcs/sources_1/bd/design_1/design_1.bd"]
    close_bd_design     [get_bd_designs "design_1"]
    putf $::BLUE_COLOUR ">>buildproj INFO: Block Diagram IPI design_1 is imported and regenerated."

    putf $::BLUE_COLOUR ">>buildproj INFO: proj_add_sources is completed ......."
}
# proj_add_sources


# Project custom properties / settings -------------------------------------------------------------
proc proj_set_properties {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_set_properties is running ......."

    # Set top level file for RTL and Sim -----------------------------------------------------------
    set_property top $::TOP_NAME [get_filesets "sources_1 sim_1"]

    # Set top level parameters / generics ----------------------------------------------------------
    # set_property generic " \
        # PLACEHOLDER=$PLACEHOLDER \
    # " [get_filesets "sources_1 sim_1"]

    # Set any project Synth/Impl/Bitstream specific properties/overrides ---------------------------
    putf $::BLUE_COLOUR ">>buildproj INFO: setting optional project build properties."

    # OOC run settings
    # set_property strategy Flow_PerfOptimized_high [get_runs *ip_name*synth_1]

    # Synthesis run settings
    # Do not let the tool flatten hierarchy. Simplifies debugging, at a slight cost
    # of reduced tool optimization.
    set_property STEPS.SYNTH_DESIGN.ARGS.FLATTEN_HIERARCHY none [get_runs synth_1]

    # # Implementation run settings
    # set_property strategy Performance_Explore [get_runs impl_1]
    # set_property STEPS.PLACE_DESIGN.ARGS.DIRECTIVE ExtraPostPlacementOpt [get_runs impl_1]
    # set_property STEPS.PHYS_OPT_DESIGN.ARGS.DIRECTIVE AggressiveExplore [get_runs impl_1]
    # set_property STEPS.ROUTE_DESIGN.ARGS.DIRECTIVE AggressiveExplore [get_runs impl_1]
    # set_property STEPS.POST_ROUTE_PHYS_OPT_DESIGN.IS_ENABLED true [get_runs impl_1]
    # set_property STEPS.POST_ROUTE_PHYS_OPT_DESIGN.ARGS.DIRECTIVE AggressiveExplore [get_runs impl_1]

    # #simulator properties
    # set_property target_simulator Questa [current_project]
    # set_property nl.process_corner fast [get_filesets sim_1]
    # set_property compxlib.questa_compiled_library_dir $::env(SIM_LIB_DIR) [current_project]
    # set_property generate_scripts_only 1 [current_fileset -simset]

    # Enable xpe power report generation
    set_property OPTIONS.xpe "${::PROJECT_NAME}.xpe" [get_report_config -of_objects [get_runs impl_1] {impl_1_route_report_power_0}]

    putf $::BLUE_COLOUR ">>buildproj INFO: proj_set_properties is completed ......."
}
# proj_set_properties


# Report project creation completed ----------------------------------------------------------------
proc proj_creation_completed {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_creation_completed is running ......."
    update_compile_order -fileset sources_1
    putf $::BLUE_COLOUR ">>buildproj INFO: Vivado project generation is completed. SUCCESS!"
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_creation_completed is completed ......."
}
# proj_creation_completed


# Run PAR (Place and Route) - Synth/Impl/Bitstream -------------------------------------------------
proc proj_par_run {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_par_run is running ......."

    putf $::BLUE_COLOUR ">>buildproj INFO: Commencing Synth/Impl/Bitstream buildflow..."
    set_param general.maxThreads $::MAX_THREADS

    set ::PART_IS_ZYNQ 0
    set ::PART_IS_VERSAL 0
    # Get the 3rd and 4th characters of the part string: "xc??..."
    set part_family_code [string range [get_property PART [current_project]] 2 3]
    # Zynq-7000 or Zynq Ultrascale+ MPSoC/RFSoC or Kria
    if {$part_family_code=="7z" || $part_family_code=="zu" || $part_family_code=="k2"} {
        set ::PART_IS_ZYNQ 1
    }
    # Versal AI Core or AI Edge or HBM or Prime or Premium
    if {$part_family_code=="vc" || $part_family_code=="ve" || $part_family_code=="vh" || $part_family_code=="vm" || $part_family_code=="vp"} {
        set ::PART_IS_VERSAL 1
    }

    if {$::PART_IS_VERSAL == 1} {
        launch_runs impl_1 -jobs $::MAX_JOBS -to_step write_device_image
    } else {
        launch_runs impl_1 -jobs $::MAX_JOBS -to_step write_bitstream
    }
    wait_on_run impl_1
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_par_run is completed ......."
}
# proj_par_run


# Post-PAR exports - Export SDK HW definition with bitstream ---------------------------------------
proc proj_postpar_exports {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_postpar_exports is running ......."

    if {$::PART_IS_ZYNQ == 1 || $::PART_IS_VERSAL == 1} {
        write_hw_platform -fixed -include_bit -force -file ${::pPROJECT_DIR}/${::TOP_NAME}.xsa
        putf $::BLUE_COLOUR ">>buildproj INFO: Hardware definition exported to: ${::pPROJECT_DIR}/${::TOP_NAME}.xsa"
    }

    # Run any project-specific post-build commands
    # # export functional simulation files
    # export_ip_user_files -no_script -force
    # export_simulation  -lib_map_path "$::env(SIM_LIB_DIR)" -absolute_path -force -directory "[file dirname $proj_dir]/sim_questa_func_export" -simulator questa  -ip_user_files_dir "$proj_dir/$proj_name.ip_user_files" -ipstatic_source_dir "$proj_dir/$proj_name.ip_user_files/ipstatic" -use_ip_compiled_libs

    # # exporting timing simulations files
    # launch_simulation -mode post-implementation -type timing

    putf $::BLUE_COLOUR ">>buildproj INFO: proj_postpar_exports is completed ......."
}
# proj_postpar_exports


# Post-PAR copy output products to results directory -----------------------------------------------
proc proj_postpar_copy_outputproducts {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_postpar_copy_outputproducts is running ......."

    set impl_dir [get_property DIRECTORY [get_runs impl_1]]
    file mkdir ${::pRESULTS_DIR}
    # pdi file for Versal images
    if {[file exists "${impl_dir}/${::TOP_NAME}.pdi"]==1} {
        file copy -force "${impl_dir}/${::TOP_NAME}.pdi" "${::pRESULTS_DIR}/${::PROJECT_NAME}.pdi"
    }
    # bit file for non-Versal bitstreams
    if {[file exists "${impl_dir}/${::TOP_NAME}.bit"]==1} {
        file copy -force "${impl_dir}/${::TOP_NAME}.bit" "${::pRESULTS_DIR}/${::PROJECT_NAME}.bit"
    }
    # debug probes file
    if {[file exists "${impl_dir}/${::TOP_NAME}.ltx"]==1} {
        file copy -force "${impl_dir}/${::TOP_NAME}.ltx" "${::pRESULTS_DIR}/${::PROJECT_NAME}.ltx"
    }
    # tcl console log file
    file copy -force "${impl_dir}/runme.log" "${::pRESULTS_DIR}/"
    # xpe power estimate file
    file copy -force "${impl_dir}/${::PROJECT_NAME}.xpe" "${::pRESULTS_DIR}/"
    # report files
    file copy -force {*}[glob "${impl_dir}/*.rpt"] "${::pRESULTS_DIR}/"
    # hardware export file
    if {[file exists "${::pPROJECT_DIR}/${::TOP_NAME}.xsa"]==1} {
        file copy -force "${::pPROJECT_DIR}/${::TOP_NAME}.xsa" "${::pRESULTS_DIR}/${::PROJECT_NAME}.xsa"
    }
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_postpar_copy_outputproducts is completed ......."
}
# proj_postpar_copy_outputproducts


# Check PAR timing status --------------------------------------------------------------------------
proc proj_postpar_check_status {} {
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_postpar_check_status is running ......."

    if {[expr [get_property STATS.TNS [get_runs impl_1]] >= 0] && [expr [get_property STATS.THS [get_runs impl_1]] >= 0]} {
        putf $::GREEN_COLOUR ">>buildproj INFO: ${::PROJECT_NAME} build passed timing!"
    } else {
        putf $::RED_COLOUR ">>buildproj ERROR: ${::PROJECT_NAME} build failed timing! -  TNS= ${[get_property STATS.TNS [get_runs impl_1]]}    THS=${[get_property STATS.THS [get_runs impl_1]]}"
    }
    putf $::BLUE_COLOUR ">>buildproj INFO: ${::PROJECT_NAME} build completed!"
    putf $::BLUE_COLOUR ">>buildproj INFO: proj_postpar_check_status is completed ......."
}
# proj_postpar_check_status


