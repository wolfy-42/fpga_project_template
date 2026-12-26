This repo is a Vivado FPGA project template. Quartus and Lattice variants live on other branches.

Start a new design by copying the `dev` folder.

## Build Scripts
Build logic lives in `dev/builds/scripts`, split into shared libraries and a per-design runner:
- `buildproj_lib_common.tcl` - shared helper procedures and console output formatting.
- `buildproj_lib_paths.tcl` - derives project paths (rtl, ip, bd, constraints, rdl, outputs) from the script location.
- `buildproj_lib_vivado.tcl` - project creation, source-adding and PAR run procedures. The source lists (RDL generation, RTL files, IP scripts, constraints, BDs) are in `proj_add_sources`.
- `buildproj_lib_core_revision_csr_refresh.tcl` - writes the build values (date, time, git hash, Jenkins number) as one-line RDL files in `dev/rdl/modules`; `make rdl_refresh` (in `dev/builds/scripts`) runs it with `tclsh` and then runs `make -C dev/rdl rdl`, so the values become the reset values of the `core_revision_csr` registers (needs the peakrdl venv from `dev/tools/peakrdl`).
- `buildproj_runme.tcl` - per-design script. Sets project name, version, part, and top module, then calls the shared procedures to create the project and optionally run the build.

Copy `buildproj_runme.tcl` per design or configuration and adjust its variables. Source it with `-tclargs nobuild` to only create the project without running synth/impl/bitstream; note that a build later launched manually from the GUI will not archive outputs. Add `-tclargs rdl` (with or without `nobuild`, any order) to also write new build values and regenerate the RDL outputs first; without it the script uses the committed outputs in `dev/rdl/generated`.

Vivado projects are created under `dev/builds/vivado/<project>_<version>`. Outputs (bit/pdi, ltx, xsa, xpe, log, rpt) are archived to `dev/builds/loads/<project>_<version>`, or to the `BITSTREAM_FPGA_PATH` environment variable if set. Re-running a build overwrites any existing project/output with the same name and version.

The `Makefile` wraps common flows: `make build`, `make build_gui`, `make gui`, `make rdl_refresh`, `make compile_simlib`, `make export_sim_functional`, `make export_sim_timing`, `make clean`. Only `make build` runs `make rdl_refresh` (new build values, regenerated RDL outputs) before Vivado; the other targets leave `dev/rdl` untouched, so manual development causes no changes in the generated files.

## IPs and Block Designs
Check in Vivado IPs and BDs as tcl scripts, never as generated outputs.
- BD: `write_bd_tcl -no_ip_version -force <path/bd_name.tcl>`
- RTL IP: `write_ip_tcl -no_ip_version -force [get_ips <ip_name>] <path/ip_name.tcl>`

Name each script after its BD/IP module. The `-no_ip_version` flag eases migration across Vivado versions, at some risk. Some IPs only record user-modified parameters when writing a script, so a script that fails to reproduce a design may need manual parameter fixes; commit and rebuild often to catch this early.

The project uses Vivado 2025.2 (`dev/builds/scripts/Makefile` `MODULE`). The IP and BD scripts are written by 2025.2 and the AXI Switch IP needs 2025.1 or later.

### Register interconnect
The CSR register blocks sit in RTL, not in the block design:
- `dev/bd/design_1.tcl` - Zynq UltraScale+ PS, SmartConnect and reset; the PS address window `0xA0000000` (512 KB) leaves the BD as the AXI4-Lite port `SC_M00_AXI` (on `pl_clk0`).
- `dev/ip/axil_switch_csr.tcl` - AXI Switch IP (1 x 4, AXI4-Lite, 32-bit), instantiated in `dev/rtl/core.sv` through `dev/rtl/axil_switch_csr_wrap.sv`, which maps the IP's flat ports to `axil_if` AXI4-Lite interfaces (`dev/rtl/axil_if.sv`; subordinate port `from_cpu_bd_axil_if`, manager array `from_cpu_switch_axil_if[0..3]`). If the switch IP gets more or fewer ports, update the wrapper. M00 `0xA0010000` `core_revision_csr`, M01-M03 `0xA0020000` / `0xA0030000` / `0xA0040000` `axil_dummy_subordinate` placeholders (writes ignored, reads return `0xDEADBEEF`), 64 KB each. Other addresses in the window return a decode error.
- To add a register block, replace a placeholder or add a switch port (re-run `write_ip_tcl`) and widen the BD window if needed. A BD address range must start on a multiple of its size.

External vendor IPs go in `dev/ip_repos`, added as a user IP repository. If multiple versions of an IP live there, Vivado picks the highest version unless one is pinned explicitly. Generated IP outputs are cached in `dev/ip_cache` to speed up re-synthesis; its contents are not checked in.

## SystemRDL Registers
`dev/rdl` holds register definitions and their generated outputs.
1. Put module `.rdl` files in `dev/rdl/modules`; shared include files go in `dev/rdl/includes`.
2. Edit `dev/rdl/fpga_top_address_map_documentation_csr/fpga_top_address_map_documentation_csr_rdl.rdl` for full-chip HTML documentation, or comment it out in `build_rdl.py` to skip it.
3. Adjust `build_rdl.py` for the CPU interface, address width, or peakrdl version as needed.
4. Run `build_rdl.py` (or `make rdl` in `dev/rdl`, which recompiles with the current build values).

The four `core_revision_csr_*_value.rdl` files in `dev/rdl/modules` (BUILD_TIME, BUILD_DATE, BUILD_GITHASH, JENKINS_BUILD_NUMBER) hold one line each (e.g. `BUILD_DATE[31:0] = 0x20261029;`) and are included by `core_revision_csr_rdl.rdl` as the last line of their register. `make rdl_refresh` in `dev/builds/scripts` (run by `make build`) or `-tclargs rdl` overwrites them with the real build values; the committed copies have placeholder (zero) values. `make rdl` in `dev/rdl` only regenerates the outputs from the current values.

Generated output in `dev/rdl/generated`:
- `cheader` - C headers (`.h`)
- `html` - top-down HTML documentation (`.html`)
- `python` - Python register access package
- `rtl` - SystemVerilog RTL and packages (`.sv`), plus a hwif report (`.rpt`)
- `uvm` - UVM simulation packages (`.sv`)
- `rdl_plugins_used.log` - generation time, peakrdl version and plugins used

Check each module's `*_hwif.rpt` to confirm all hardware-interface signals are assigned. All generated output is checked in except `generated/html` (git-ignored, rebuilt by `make rdl`; view it with `make html-server-start`).
