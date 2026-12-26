#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Helper script used during build. The proc core_revision_csr_refresh writes the
#                build values (build date/time, git hash MSBs, Jenkins build number) of the
#                core_revision_csr registers as small SystemRDL files, one line each, into the RDL
#                modules folder next to core_revision_csr_rdl.rdl. That file includes each of them
#                as the last line of the register, so the values become the register reset values.
#                Each file has one line of the form  FIELD[msb:lsb] = 0x<value>;
#                Git information is fetched from the local clone, so this must be run from within the
#                Git repo folder structure.
#                Usage: core_revision_csr_refresh <rdl_modules_dir>
#--------------------------------------------------------------------------------------------------

proc core_revision_csr_refresh {rdl_modules_dir} {
    # build date/time in UTC, taken ONCE so every value uses the same time.
    # The decimal digits are written as hex digits (the value is BCD), so the register reads as the
    # decimal date/time when printed in hex: 2026-10-30 12:25:12 is 0x20261030 and 0x122512, never
    # with the hex digits A-F.
    set seconds [clock seconds]
    set build_date [clock format $seconds -gmt True -format "%Y%m%d"]    ;  # 32-bit hex, YYYYMMDD
    set build_time [clock format $seconds -gmt True -format "%H%M%S"]    ;  # 24-bit hex, HHMMSS

    # top 32 bits of the git commit hash
    set git_hash "00000000"
    if {[catch {exec git log -1 --format=format:%H} res]} {
        puts "Git repo info not available!"
    } else {
        set git_hash [string range $res 0 7]
    }

    # BUILD_NUMBER from the Jenkins environment; 0 if not available or not a number
    set jenkins_build_number 0
    if {[info exists ::env(BUILD_NUMBER)] && [string is integer -strict $::env(BUILD_NUMBER)]} {
        set jenkins_build_number $::env(BUILD_NUMBER)
    }

    # file name (without folder) -> its one line
    set files [list \
        core_revision_csr_build_date_value.rdl            "BUILD_DATE\[31:0\] = 0x$build_date;" \
        core_revision_csr_build_time_value.rdl            "BUILD_TIME\[23:0\] = 0x$build_time;" \
        core_revision_csr_build_githash_value.rdl         "BUILD_GITHASH\[31:0\] = 0x$git_hash;" \
        core_revision_csr_jenkins_build_number_value.rdl  "JENKINS_BUILD_NUMBER\[31:0\] = [format 0x%X $jenkins_build_number];" \
    ]

    # no catch below - fail the build immediately on file errors
    foreach {file_name line} $files {
        set fp [open [file join $rdl_modules_dir $file_name] w]
        puts $fp $line
        close $fp
    }
}
