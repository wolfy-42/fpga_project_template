#!/usr/bin/env python3
#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Generates the RDL outputs (regblock RTL, C header, Python, uvm, and the full-chip
#                html, markdown, docx and pdf documentation) with peakrdl.
#                A plain list of commands: add a block of commands for every new RDL module.
#                peakrdl must be on PATH: run it with "make -C dev/rdl rdl", which uses the venv
#                from dev/tools/peakrdl, or activate that venv first.
#--------------------------------------------------------------------------------------------------

# peakrdl tool packages used below and where they come from:
#
# | #  | Subcommand | Output                | Package            | On GitHub? | Link                                             |
# |----|------------|-----------------------|--------------------|------------|--------------------------------------------------|
# | 1  | (CLI)      | peakrdl command       | PeakRDL (peakrdl-cli) | Yes     | https://github.com/SystemRDL/PeakRDL             |
# | 2  | (library)  | SystemRDL compiler    | systemrdl-compiler | Yes        | https://github.com/SystemRDL/systemrdl-compiler  |
# | 3  | regblock   | RTL register block    | PeakRDL-regblock   | Yes        | https://github.com/SystemRDL/PeakRDL-regblock    |
# | 4  | html       | Full-chip HTML docs   | PeakRDL-html       | Yes        | https://github.com/SystemRDL/PeakRDL-html        |
# | 5  | uvm        | UVM register model    | PeakRDL-uvm        | Yes        | https://github.com/SystemRDL/PeakRDL-uvm         |
# | 6  | c-header   | C header              | PeakRDL-cheader    | Yes        | https://github.com/SystemRDL/PeakRDL-cheader     |
# | 7  | python     | Python register access package | PeakRDL-python | No (third party) | https://github.com/krcb197/PeakRDL-python |
# | 8  | markdown   | Full-chip Markdown docs | PeakRDL-Markdown | Yes        | https://github.com/SystemRDL/PeakRDL-Markdown    |
# | 9  | docx       | Full-chip Word (.docx) docs | PeakRDL-docx | No (third party) | https://github.com/nijmeijer/PeakRDL-docx  |
#
# The subcommand name is registered by each package, so it can differ from the package name
# (e.g. package PeakRDL-cheader provides the subcommand c-header).
# IP-XACT is not used (rules.md): PeakRDL-ipxact, PeakRDL-systemrdl and the peakrdl meta-package
# are not installed.
# | 10 | pdflight   | Full-chip PDF docs    | peakrdl-pdflight   | Yes (our own) | https://github.com/wolfy-42/peakrdl-pdflight |
#
# Rows 1-9 are checked out in dev/tools/peakrdl and installed by dev/tools/peakrdl/install_peakrdl.py;
# row 10 is installed by the same script from its local folder.

import os
import subprocess
import sys

# all paths below are relative to the location of this script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# regblock code generation options (passed to "peakrdl regblock" only):
#   --cpuif axi4-lite-flat  CPU interface of the generated register block: AXI4-Lite slave, with
#                           each AXI signal as its own flat port (no SystemVerilog interface),
#                           which suits Verilog wrappers and Vivado IP integrator.
#   --default-reset rst_n   Name of the reset signal used for all registers/fields. The "rst_n"
#                           (active-low) name is the default reset unless a field overrides it.
#   --addr-width 16         Width of the CPU interface address bus in bits, i.e. the register
#                           block decodes a 64 KiB address space (offsets 0x0000-0xFFFF).
#   --rt-read-fanin         Retime the read fan-in (read-data mux) with a register stage to
#                           improve timing on larger register blocks, at the cost of an extra
#                           cycle of read latency.
#   --hwif-report           Also write a "*_hwif.rpt" report listing every hardware-interface
#                           signal the block exposes, to check each one is driven/used in the RTL.
OPTS = "--cpuif axi4-lite-flat --default-reset rst_n --addr-width 16 --rt-read-fanin --hwif-report"

# stop before deleting anything if an output is still open (e.g. the pdf in a viewer): on NFS an
# open file cannot be removed, so "rm -rf" would stop halfway with most outputs already deleted.
# fuser lists (on stderr) every file that a process on this machine has open.
busy = subprocess.run("find generated -type f -exec fuser {} + 2>&1 >/dev/null", shell=True,
                      stdout=subprocess.PIPE, universal_newlines=True).stdout.replace(":", "").split()
if busy:
    sys.exit("ERROR: close these open files first (nothing was deleted): " + " ".join(busy))

# every run starts by removing the whole old generated folder (so no stale file survives),
# then the output folders are recreated
subprocess.run("rm -rf generated", shell=True, check=True)
subprocess.run("mkdir -p generated/cheader generated/docx generated/html generated/markdown generated/pdf generated/python generated/rtl generated/uvm", shell=True, check=True)

# log when the outputs were generated, the peakrdl version and the plugins (exporters) used
subprocess.run("echo \"RDL registers last generated on $(date +%Y-%m-%dT%H:%M:%S%z) with peakrdl $(peakrdl --version).\" > generated/rdl_plugins_used.log", shell=True, check=True)
subprocess.run("peakrdl --plugins >> generated/rdl_plugins_used.log", shell=True, check=True)

#--------------------------------
# module: core_revision_csr_rdl
#--------------------------------
subprocess.run("peakrdl regblock includes/include_reg_rdl.rdl modules/core_revision_csr_rdl.rdl -o generated/rtl --module-name core_revision_csr_rdl " + OPTS, shell=True, check=True)
subprocess.run("peakrdl uvm includes/include_reg_rdl.rdl modules/core_revision_csr_rdl.rdl -o generated/uvm/core_revision_csr_rdl_uvm_pkg.sv", shell=True, check=True)
subprocess.run("peakrdl c-header includes/include_reg_rdl.rdl modules/core_revision_csr_rdl.rdl -o generated/cheader/core_revision_csr_rdl.h", shell=True, check=True)
subprocess.run("peakrdl python includes/include_reg_rdl.rdl modules/core_revision_csr_rdl.rdl -o generated/python", shell=True, check=True)

#--------------------------------
#     top documentation rdl
#--------------------------------
# full-chip documentation (comment out a line to skip that output). The top rdl file must be
# last, and all module files it instantiates must be listed before it.
TOP = "includes/include_reg_rdl.rdl modules/core_revision_csr_rdl.rdl fpga_top_address_map_documentation_csr/fpga_top_address_map_documentation_csr_rdl.rdl"
# html: interactive pages (view with "make html-server-start")
subprocess.run("peakrdl html " + TOP + " -o generated/html", shell=True, check=True)
# markdown: one .md file with all registers
subprocess.run("peakrdl markdown " + TOP + " -o generated/markdown/fpga_top_address_map_documentation_csr.md", shell=True, check=True)
# docx: one Word document with all registers
subprocess.run("peakrdl docx " + TOP + " -o generated/docx/fpga_top_address_map_documentation_csr.docx", shell=True, check=True)
# pdf: one PDF with all registers (our own exporter peakrdl-pdflight; options --title, --page-size)
subprocess.run("peakrdl pdflight " + TOP + " -o generated/pdf/fpga_top_address_map_documentation_csr.pdf", shell=True, check=True)

print("Done! Outputs created in generated/")
