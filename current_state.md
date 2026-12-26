# Current State

Update this file after every significant interaction so the next session can
pick up context without re-deriving it. Read it first at the start of a
session.

## Last updated
2026-11-09

## Branch
`master` (new repo, see "New git repo" below; was `vivado_changes_desv` in the old, deleted repo)

## Scaffold status
`CLAUDE.md`, `rules.md`, `rules_hdl.md`, `current_state.md`, `openitems.md`,
`README.md` — all at repo root (rules_hdl.md new 2026-11-08, not committed yet;
CLAUDE.md imports both rules files).
- `rules_hdl.md` (RTL/HDL coding rules, own numbering): 1 reset `if` stands
  alone, functional logic inside its `else begin ... end`, no `else if` chained
  onto the reset branch. User chose to keep rules.md rule 10 (hwif report) in
  rules.md.
- `rules.md` has 21 numbered rules (technical conventions 1-11; 12 read-
  before-edit/backup; 13 rules live only in rules.md, HDL coding rules only in
  rules_hdl.md; 14 track open items in
  `openitems.md`; 15 confirm `openitems.md` is clear before compiling;
  16 always re-read a file right before changing it, even if read earlier
  in the session, since the user edits files directly outside this tool;
  17 save `current_state.md` after 15 minutes idle; 18 use as few Bash
  commands as possible, prefer the dedicated tools; 19 IP-XACT not used:
  no PeakRDL-ipxact/-systemrdl, no `peakrdl` meta-package; 20 never assume,
  always ask; 21 intermediates not related to project files never go into git,
  use .gitignore).
- `openitems.md` has open items OI.1.1-OI.1.6, OI.4.2, OI.5.1 and OI.5.2.

## Major work this session: build-info/CSR module overhaul
The build-info register block was renamed, trimmed, and restructured
throughout. Final state (all file names/identifiers final as of now):
- **RTL**: `dev/rtl/core_revision_csr.sv` (top module `core_revision_csr`),
  `dev/rtl/core_revision_csr_wrapper.v` (IPI
  wrapper, module name inside is still `core_revision_csr_ipi` — only the
  *file* was renamed from `core_revision_csr_ipi.v`).
- **RDL**: `dev/rdl/modules/core_revision_csr_rdl.rdl` (addrmap
  `core_revision_csr_rdl`). Register types
  (`core_version_t`, `build_date_t`, `build_time_t`, `git_hash_t`,
  `build_name_t`, `jenkins_build_number_t`) are declared by name, scoped
  inside the addrmap (not file-global — this was a deliberate user choice).
  Fields in `core_version_t` are `VERSION_ID`/`VERSION_MAJOR`/
  `VERSION_MINOR`/`VERSION_REV` (was `ID`/`MAJOR`/`MINOR`/`REV`).
- **Removed registers**: `GIT_DATE`, `GIT_TIME`, `GIT_FLAGS`,
  `GIT_BRANCH_NAME` (keep only `GIT_HASH`, top 32 bits of the commit hash),
  and `USER_VERSION` (was redundant with `BUILD_DATE`/`BUILD_TIME` and had a
  bit-width overflow bug with the default `VERSIONSTRING` format — removed
  entirely rather than fixed). Current register map: `INFO_MODULE_VERSION`,
  `BUILD_DATE`, `BUILD_TIME`, `GIT_HASH`, `BUILD_NAME`,
  `JENKINS_BUILD_NUMBER`. `0x4` (old `USER_VERSION`) and `0x14`-`0x2F` (old
  git fields) are now reserved gaps — addresses were not renumbered.
- **Top-level address map**: `dev/rdl/top/top_address_map.rdl` →
  `dev/rdl/fpga_top_address_map_documentation_csr/fpga_top_address_map_documentation_csr_rdl.rdl`
  (directory and file both renamed). Places `core_revision_csr_rdl` at
  `0xA0010000`, matching the real BD address (the placeholder range follows
  at `0xA0020000`). A local "absolute address" addrmap was added to
  `core_revision_csr_rdl.rdl` and then removed again per user request (the
  doc map already covers it) — don't re-add it without being asked.
  `build_rdl.sh` (since converted to `build_rdl.py`, see below) was touched (added then reverted `--top` flag) to match;
  it's back to its original simple form.
- **UDP include file**: `dev/rdl/includes/regblock_udps.rdl` → removed
  (confirmed unused anywhere) → restored with per-property descriptive
  comments when asked → renamed to `dev/rdl/includes/include_reg_rdl.rdl`.
- **Package generator**: `buildproj_lib_core_revision_csr.tcl` no longer
  exports `CORE_REV_CSR_BLD_GITCOMMIT_DATE/TIME/ISCLEAN/ISMASTER`,
  `CORE_REV_CSR_BLD_GITBRANCH_*`, or `CORE_REV_CSR_BLD_USER_VERSION` (register fields removed),
  (all of that data collection has since been removed too — see "Package
  generator trimmed" below).
- `buildproj_lib_vivado_sources.tcl` import paths updated to match every
  rename above (the former VHDL branch has since been removed).

## Repo-wide cleanup this session
- **Company branding removed** from all hand-maintained source (not
  archive/generated/Vivado-output dirs): copyright lines replaced with
  SPDX-only, company-specific package names and hostnames
  genericized, `Project` header field unified to `FPGA Project Template`,
  `Created` dates unified to `2026-10-13`, `Author` unified.
- **Unified file header** applied to every hand-maintained file (tcl, xdc,
  Makefile, sv, v, rdl): SPDX line, Project/Author/Created block, border,
  Description/Updated block, border — no "Filename" field, no "licenses take
  precedence" line. `dev/bd/design_1.tcl`/`design_1_wrapper.v` (Vivado/
  Xilinx tool-generated) and `dev/constraints/50_vivado_written.xdc`
  (Vivado-overwritten target) were deliberately left alone.
- **`dev/builds/scripts/` cleaned**: removed 4 obsolete `archive*/` dirs,
  `_Makefile_`, unused `zynq_usp_bd.tcl` (confirmed with user first, no git
  backup existed), stray Vivado run artifacts (`vivado*.jou/.log`, `.Xil/`),
  and a 4.2MB `compile_simlib.log` that had accidentally been git-tracked
  (`git rm --cached` + deleted). `.gitignore` there now also covers `*.log`
  and `.Xil/`.
- `Jenkinsfile`, `dev/bd/sidewinder_xdma.tcl`, and the old `vivadoproj_*`/
  `package_creation.tcl` scripts are deleted (pre-existing from before this
  session, pending commit). The `Jenkinsfile` removal is intentional; the
  README CI section and the old CI rule were removed.

## Open items (see `openitems.md` for full detail)
- OI.4.2: core_revision_csr irq_in sources (tied 0) and irq output destination (unconnected);
  user: leave open for now.
- OI.5.2: rest of the CSR naming convention (registers, fields, RDL/RTL file and module names);
  the CSR hardware interface part is done (rules_hdl.md rule 6). No CSR renames until given.
- Closed 2026-11-09: OI.1.1 (value files stay committed with zero placeholders), OI.1.2 (rdl
  stays in the build flow; all generated outputs committed), OI.1.3 (BUILD_NUMBER kept), OI.1.4
  (rule 10 kept), OI.1.5 (YYYYMMDD kept), OI.1.6 (make rdl only in make build, see below),
  OI.5.1 (clock/reset convention = rules_hdl.md rule 5).
- OI.2 closed 2026-11-01: the user accepted PeakRDL-docx (no license) and
  PeakRDL-Markdown (GPL-3.0) in the committed zip, with a LICENSE_WARNING.txt
  inside the zip; the zip was rebuilt.

## Process notes
- Everything is committed as of 2026-11-01 (peakrdl install rework with uv, rules 19/20,
  OI.2, markdown/docx outputs). `uv/` and `venv/` are gitignored and rebuilt by the script.
- The user frequently edits files directly (IDE) between my turns — always
  re-read before editing (rule 16). This has already caused a few
  out-of-sync surprises (renamed files, moved addrmap braces, etc.) that
  needed reconciling.
- `make -C dev/rdl rdl` has been run successfully with the local venv
  (2026-10-29/30); outputs are in `dev/rdl/generated/`. No Vivado build has
  been run since the renames (proc `core_revision_csr`, address map
  `0xA0010000`) nor since the refactoring below.
- Build values as RDL reset values (2026-10-30, replaces the old package
  file): the proc `core_revision_csr <rdl_modules_dir> [fpga_name]` writes 8
  one-line files `dev/rdl/modules/core_revision_csr_<field>_value.rdl`
  (e.g. `BUILD_DATE[31:0] = 0x20261030;`); `core_revision_csr_rdl.rdl`
  `` `include ``s each one as the last line of its register. All registers are
  `hw = na`, so the generated RTL has no `hwif_in`; `core_revision_csr.sv` is
  just the AXI-Lite wrapper around `core_revision_csr_rdl`. `VERSION_REV` is a
  constant 0x00 in the RDL. Date/time are decimal digits written as hex (BCD).
  The Vivado step `proj_gen_revision_rdl` (`buildproj_lib_vivado_sources.tcl`)
  writes the files and runs `make -C dev/rdl rdl` before the RTL import.
  Committed value files hold placeholder zeros. Tested: the proc with tclsh,
  `make rdl`, `xvlog` on the generated RTL; NOT tested in a Vivado build.
- `BUILD_NAME` is now four registers `BUILD_NAME_0..3` at 0x30/0x34/0x38/0x3C;
  `BUILD_NAME_3` holds the first 4 characters (first char in bits [31:24]),
  `BUILD_NAME_0` the last 4 (last char in bits [7:0]); the name is cut/null
  padded to 16 characters; each value file has a comment with the ASCII text.
- Open items `OI.1.1`-`OI.1.5` (see `openitems.md`) are pending decisions
  about this refactoring; confirm them before any compile.

## build_rdl.sh -> build_rdl.py
`dev/rdl/build_rdl.sh` was converted to `dev/rdl/build_rdl.py` (Python 3.6
compatible, same options/steps; emulates `module load peakrdl` by importing
the env from a login bash if `peakrdl` isn't on PATH). Old `.sh` deleted
(backup at the session scratchpad). References updated in `Makefile`
(`make rdl`), `README.md`, `rules.md` (rule 9). Not yet run (no peakrdl here).

## Package generator trimmed (latest)
`buildproj_lib_core_revision_csr.tcl` now collects/exports only what
`core_revision_csr` uses (build date/time, git hash MSBs, FPGA name, Jenkins
number; full git hash kept for the log). Removed: user version arg/var, all
other git fields, master-branch logic, and ALL VHDL package code (only
`core_revision_csr` remains, formerly `generate_sysverilog_packagefile`). Caller in
`buildproj_lib_vivado_sources.tcl` updated (no VHDL pkg, no VERSIONSTRING arg).
Remaining VHDL code elsewhere (TARGET_LANGUAGE branch in sources tcl,
`regblock-vhdl` in `build_rdl.py`) untouched — see OI.1.1.

## VHDL removed (latest)
All VHDL code removed: VHDL package generation, the `TARGET_LANGUAGE ==
"VHDL"` source-import branch, and `regblock-vhdl`/`rtlvhdl` in
`build_rdl.py`; README/rules updated. `OI.1.1` resolved and deleted.
`TARGET_LANGUAGE` var itself kept (Vivado `target_language` = Verilog).

## Package generator: log removed; then reduced to a single proc (no namespace/helper procs)
Per "keep only the tcl needed to generate the used RDL registers": the build
log (`write_package_buildlog`, full git hash, `log_filepath` arg, `.log`
copy into `loads/` in `buildproj_lib_vivado.tcl`) is gone. Signature is now
`core_revision_csr <sv_path> <pkg_name> [fpga_name]` (proc renamed from
`generate_sysverilog_packagefile` on 2026-10-29).

Renamed `buildproj_lib_revpackage_creation.tcl` -> `buildproj_lib_core_revision_csr.tcl` (refs updated).

`build_rdl.py` simplified to a flat list of `subprocess.run` commands (no
loops/functions/autodetect/module-load). Add a command block per new module by hand;
peakrdl must already be on PATH. Still unrun (no peakrdl here).

## New git repo (2026-10-27)
User deleted the old `.git`. A fresh repo was created on `master` and all sources
committed as `41bdf68` (41 files). Old `.git` could not be fully moved away (NFS-locked
pack files remain in `.git/objects/pack`, harmless). No remote is configured (old remote was
an old remote URL; the new history is unrelated to it).
A root `.gitignore` ignores `venv/`, the cloned peakrdl repos and Python caches.

## PeakRDL tooling (2026-10-27/28, reworked 2026-11-01)
- `dev/tools/peakrdl/` holds full clones of 9 GitHub repos, each on its recorded revision
  (checked 2026-11-01, no local changes): systemrdl-compiler v1.33.0, PeakRDL-regblock v1.3.1,
  PeakRDL-html v2.12.2, PeakRDL-uvm v2.4.0, PeakRDL-cheader v1.1.0, PeakRDL-python 4.0.0
  (`github.com/krcb197`), PeakRDL v1.5.0 (only peakrdl-cli installed), PeakRDL-Markdown v1.0.3
  (GPL-3.0), PeakRDL-docx commit f92b5a0 (`github.com/nijmeijer`, no tags/no license, = PyPI
  0.4.7 code). PeakRDL-ipxact, PeakRDL-systemrdl and the `peakrdl` meta-package are removed
  (rule 19; listed as "NOT INSTALLED" in the script's table). PeakRDL-docx declares the
  meta-package, so it is installed `--no-deps` plus pyquery/python-docx (`NO_DEPS`); `pip`
  reports "peakrdl-docx requires peakrdl, which is not installed" - expected.
- `install_peakrdl.py` / `Makefile` modes: `pip_recorded`, `pip_latest`, `clone`, `zip` (deletes
  the repos, one `unzip` of the whole zip, no checks), `local` (installs repos as they are, no
  checks; `check_local_repos` removed), `makezip` (one `zip -qy -@` of the git-tracked files +
  `.git` of each repo, no build files, plus `peakrdl_versions.txt` and `LICENSE_WARNING.txt`; no
  revision check). REPOS revisions may be tags or 40-char commit hashes.
- `peakrdl_repos.zip` rebuilt 2026-11-01 with the 9 current repos (28 MB, 1939 files); unpacked
  in scratch, all 9 on their recorded revisions with no changes.
- Venv Python: the system python3.12/3.11 have no `Python.h` (no python*-devel on
  the build host), so systemrdl-compiler's C++ parser build fails and its no-binary fallback
  then fails inside setuptools ("Cannot update time stamp of directory ... egg-info",
  FileNotFoundError). Fix (2026-11-01): the script downloads uv 0.13.6 into
  `dev/tools/peakrdl/uv/` (gitignored) and builds the venv from uv's Python 3.12 (3.12.16),
  which has headers. `--python`/`PYTHON=` still override. `make install_local` ran OK from
  this session on 2026-11-01: all 9 installed editable, C++ parser built, `peakrdl --plugins`
  = html, regblock, docx, markdown, python, c-header, uvm; no importers.
- `make venv [PYTHON_VERSION=3.12]` (mode `venv`, `--python-version`): only creates an empty
  venv from uv's Python of that version; stops if `venv/` exists. The install_* targets reuse an
  existing venv and add the tools. Tested (refuses existing venv; new 3.11 venv in scratch).
- Not tested yet: `install_clone`, `install_zip` and `install_pip_*` with the uv change.
- `dev/rdl/Makefile` (`make rdl`) puts the venv on PATH and runs `build_rdl.py`.
  `make html` (2026-11-01, tested OK by the user) runs `make rdl`, serves
  `generated/html` with `python3 -m http.server` on localhost:`HTML_PORT` (8000)
  and opens it in `BROWSER` (firefox). Opening `index.html` as `file://` shows
  nothing (javascript loading blocked), hence the server. `make html` refuses
  to start if the port is busy; `make html-stop` kills only the user's own
  `python -m http.server <port>` on it (never another program). Both tested.
- Every `make rdl` changes committed generated files even with no RDL change: the
  html build timestamp, and the PeakRDL-python class names (hash suffixes vary per
  run, likely Python hash randomization).
- `dev/rdl/build_rdl.py`: removes the whole `generated/` folder first, then runs regblock, uvm,
  c-header (subcommand name `c-header`, package PeakRDL-cheader), python (PeakRDL-python) and the
  full-chip html, markdown (`generated/markdown/fpga_top_address_map_documentation_csr.md`) and
  docx (`generated/docx/fpga_top_address_map_documentation_csr.docx`), both committed (rule 11).
  Run OK 2026-11-01: both list all registers/fields; the docx title shows "None" (no `--title`
  given - ask the user). The svheader/htmltable commands (local plugins, not available) were
  removed. Writes `generated/rdl_plugins_used.log`.
- 2026-11-02: our own PDF exporter `dev/tools/peakrdl/peakrdl-pdflight` (gitignored, own
  `git init`, not committed yet; Apache-2.0 OR MIT; reportlab==5.1.0 pinned in its
  pyproject.toml; entry point `pdflight`; options `--title`, `--page-size letter|a4`). Layout
  decided with the user, see the plan / its README: title page, TOC, bookmarks, numbered
  sections `<num> <abs addr> <name> Size: <size>` (top without address), capital hex, addresses
  padded to the widest, child tables with links, up/back-to-top links, mem width/entries table,
  32-bit-row bit drawing, field table Bits|Name|SW access|HW access|Reset|Description
  (`<name> <desc>`, same text once, no brackets; enums; Reserved rows), Letter, header title,
  footer "Page N of M". `install_peakrdl.py` installs it from the local folder in every mode
  (`OWN_REPOS`, not in REPOS until the user gives a public git URL; missing folder -> capital
  WARNING at the end). `build_rdl.py` writes
  `generated/pdf/fpga_top_address_map_documentation_csr.pdf` (committed, rules 9/11).
  Tested: `make rdl`, edge-case RDL (64-bit reg, enum, regfile array, no name/desc, A4),
  83 links + outlines in the PDF, `make install_local` installs it.
- 2026-11-03: user review fixes in the plugin (uncommitted in its repo): links now go to the
  right page (the old footer canvas held pages back, so all link targets were on page 1; now
  onPage + a "total" form for "Page N of M"); title page centred with title, top RDL file name,
  top name/desc (each text once), "Generated: YYYY-MM-DD HH:MM"; footer on every page = PeakRDL
  module versions (left) + "Page N of M" (right); blocks/memories heading
  `<num> <start> - <last> <name> Size: <size>`; links on the heading line, no gap below it.
  Plugin repo https://github.com/wolfy-42/peakrdl-pdflight, remote origin
  git@github.com:wolfy-42/peakrdl-pdflight.git (recorded in install_peakrdl.py, build_rdl.py,
  README, pyproject). Pushed 2026-11-03: GitHub `main` = cbb7ad4 (merged GitHub's initial
  commit; LICENSE stays Apache-2.0 OR MIT, copyright wolfy-42; GitHub `master` deleted). Next:
  into REPOS + zip (OI.3.1). Bit drawing has no field names (user choice).
- 2026-11-03 later: OI.3 closed. Plugin tags v0.1.0 (6034030) and v0.1.1 (1db5dde, pushed):
  0.1.1 = every block below the top starts on a new page, TOC entries dark blue; bit drawing
  shows field names where they fit at 7-4 pt (else left out). `install_peakrdl.py`: plugin in
  REPOS at v0.1.1 (REPO_URLS github.com/wolfy-42), cloned/zipped like the others; pip modes
  install it from GitHub (`git+https`, pip_recorded @v0.1.1, pip_latest @main); clone/zip/local
  install it from its folder, missing folder -> pip uninstall + capital WARNING (tested in
  scratch; git+https install tested in scratch). `peakrdl_repos.zip` rebuilt with 10 repos.
  `build_rdl.py` stops before `rm -rf generated` if an output file is open (fuser), tested.
  Kept as chosen: memory table width decimal/entries hex, enums on a new line, reset padded to
  field width, dark blue #00008B, header also on the title page.
  Note: a PDF open in a viewer makes `make rdl` fail (NFS .nfs file in generated/pdf blocks
  `rm -rf generated`) - close the viewer first.
- Not yet done: `dev/builds/scripts/Makefile` `rdl` target still calls build_rdl.py directly with
  `module load peakrdl`; `--rt-read-fanin`/`--default-reset` option comments unverified. Generated
  RDL outputs (all of `dev/rdl/generated`, incl. `html` since 2026-10-29, rule 11) are committed; the `*_hwif.rpt` has not been
  reviewed yet.
- 2026-11-03: the user moved `dev/tools/peakrdl` into its own repo, now a git submodule
  (git@github.com:wolfy-42/peakrdl_ai_installation_manager.git; commit e87aa75). It tracks
  Makefile, install_peakrdl.py, peakrdl_repos.zip, README, license and its own AI scaffold
  (CLAUDE.md, rules.md, current_state.md, open_items.md); venv, uv and the repo clones are
  ignored by its own .gitignore. c17a866: submodule pointer at 0bc7b17, the old
  dev/tools/peakrdl/... lines removed from this repo's .gitignore.
- 2026-11-08 phase A (from the SystemRDL presentation in `references/`; `references/` is the
  user's, not to be committed - how to ignore it still to be decided): new
  `core_revision_csr_rdl` map, back to back from 0x0: MODULE_NAME_0..3 (fixed "core",
  MODULE_NAME_3 = 0x636F7265), SCRATCH_REGISTER (rw, 0x12345678), IRQ_ENABLE / IRQ_PENDING
  (woclr, posedge intr, enable = IRQ_ENABLE) / IRQ_RAW (hw w) / IRQ_FORCE (rw; ppt `intr_post`
  commented out), BUILD_TIME, BUILD_DATE, BUILD_GITHASH (was GIT_HASH), JENKINS_BUILD_NUMBER,
  FPGA_UPTIME (counter, incr input), MODULE_REVISION (was INFO_MODULE_VERSION, VERSION_* fields).
  Build-name value files and their tcl code removed (proc is now `core_revision_csr
  <rdl_modules_dir>`); git hash value file renamed `core_revision_csr_build_githash_value.rdl`.
  `make rdl` OK. RTL hookup of the new hwif ports pending (OI.4.1) - no Vivado build until then.
  Not committed yet. The submodule dev/tools/peakrdl pointer moved to 9da2125 (user's change).
- 2026-11-08 phase B (integrate the core RDL in RTL) - STOPPED by the user during step 1.
  Full plan (all answers): the Claude plan file (not in the repo).
  Decisions: interconnect = Xilinx AXI Switch IP (axi_switch 1.0; AXI Crossbar not on Versal,
  SmartConnect in RTL has no address params; AXI Switch only exists from Vivado 2025.1) ->
  project moves to Vivado 2025.2 (Makefile MODULE xilinx/vivado/2025.2, not changed yet).
  Switch `axil_switch_csr` (dev/ip/axil_switch_csr.tcl via write_ip_tcl), 4 AXI-Lite ports:
  M00 core 0xA0010000, M01-M03 0xA0020000/30000/40000 (64 KB each, every port needs a range)
  answered by `axil_dummy_subordinate` (reads 0xDEADBEEF, OKAY). BD via Vivado batch +
  write_bd_tcl: remove core_revision_csr_ipi_0, smartconnect NUM_MI 1, SC_M00_AXI reused as
  AXI4-Lite 0xA0010000/256 KB, regenerate design_1_wrapper.v. RTL in core.sv; delete
  core_revision_csr_wrapper.v; core_revision_csr gets irq_in[31:0] (0 in core.sv, ORed with
  IRQ_FORCE), irq output unconnected, 1 s tick CLK_FREQ_HZ = 100_000_000; pl_clk0 +
  peripheral_aresetn. No testbench; full build allowed despite open OI.1.x.
  Done: step 0 (IRQ descriptions: polarity, default disabled, single output; make rdl OK).
  Step 1 DONE (2026-11-08, via Vivado MCP, Vivado 2025.2): `dev/ip/axil_switch_csr.tcl`
  written by write_ip_tcl -no_ip_version from a throw-away project
  `dev/builds/vivado/axil_switch_tmp` (git-ignored); reproduction test passed (IP deleted,
  re-sourced from the script: all 2078 CONFIG values identical; generate_target OK);
  `axil_switch_csr` added to `ip_list` in buildproj_lib_vivado_sources.tcl. IP ports: aclk,
  aresetn, plus outputs aresetn_out, pc_asserted, pc_status[1:0] (protocol checker; to leave
  unconnected in core.sv), s00_axi_* and m00..m03_axi_* AXI-Lite (32-bit addr/data, *prot).
  The script has a hard "2025.2" version check (write_ip_tcl standard header).
  The Vivado MCP creates `.vivado-ai/` (session logs) in the repo root: now in the root
  .gitignore (user: intermediates not related to project files never go into git, rule 21);
  `.DS_Store` also added to the root .gitignore.
  Step 2 DONE (2026-11-08, Vivado MCP, 2025.2): `dev/bd/design_1.tcl` rewritten by
  write_bd_tcl -no_ip_version (now "2025.2" header): core_revision_csr_ipi_0 removed (no module
  reference left, the script no longer needs core RTL), smartconnect_0 NUM_MI 1, SC_M00_AXI
  AXI4LITE. ADDRESS CHANGED vs plan (user's choice): 0xA0010000/256 KB is misaligned
  ([BD 41-70]), so SC_M00_AXI is 0xA0000000, range 512 KB (0x80000); the switch IP stays as
  built (0xA0000000-0xA000FFFF and 0xA0050000-0xA007FFFF give DECERR). Fallback create_project
  line in the script now -2-i, no BOARD_PART (build sets none either).
  `dev/bd/design_1_wrapper.v` regenerated (SC_M00_AXI AXI-Lite only: addr, prot, valid/ready,
  wdata/wstrb, bresp, rdata/rresp; plus pl_clk0, interconnect_aresetn, peripheral_aresetn,
  peripheral_reset); identical to a fresh generate.
  Old critical warning "SmartConnect /M00_AXI do not share a common clock domain" (pl_clk0 port
  had empty ASSOCIATED_BUSIF): FIXED IN THE BD (user's final choice; a separate
  <bd_name>_post.tcl hook was tried and then removed at the user's request, the shared library
  has no hook). design_1.tcl now sets CONFIG.ASSOCIATED_BUSIF {SC_M00_AXI} on port pl_clk0.
  Tested in a fresh project: sourcing design_1.tcl gives 0 errors / 0 critical warnings,
  generate_target all OK, wrapper identical to dev/bd/design_1_wrapper.v.
  Throw-away Vivado projects (git-ignored): dev/builds/vivado/{axil_switch_tmp,bd_tmp,bd_check3}.
  MCP note: vivado_execute skips a command identical to one that succeeded < 2 min ago
  ("SKIPPED (duplicate)") - vary the command text when re-running a test sequence.
  Step 3 DONE (2026-11-08): `dev/rtl/core_revision_csr.sv` (CLK_FREQ_HZ param, irq_in[31:0]
  in (sync to clk), irq out, 1 s tick (sync reset like the regblock) -> FPGA_UPTIME incr,
  irq_in | IRQ_FORCE value -> IRQ_RAW.next and IRQ_PENDING.next, irq = IRQ_PENDING.intr,
  hwif_in/hwif_out connected); new `dev/rtl/axil_dummy_subordinate.sv` (accepts aw+w together,
  OKAY, reads READ_DATA 0xDEADBEEF); `dev/rtl/core.sv` rewritten (design_1_wrapper ->
  axil_switch_csr -> M00 core_revision_csr [15:0] addr, M01-M03 dummies via generate;
  pl_clk0 / peripheral_aresetn; irq_in = 0, irq and switch aresetn_out/pc_* unconnected;
  `default_nettype none` added); `git rm dev/rtl/core_revision_csr_wrapper.v`; RTL list in
  proj_add_rtl_sources: wrapper -> axil_dummy_subordinate.sv. Checked by RTL elaboration
  (synth_design -rtl, throw-away project with BD/IP in global mode): 0 errors, 0 critical
  warnings; project-RTL warnings only expected unused inputs (regblock *prot, dummy
  addr/prot/wdata/wstrb).
  Step 4 DONE: Makefile MODULE xilinx/vivado/2025.2; README "Register interconnect" section +
  Vivado 2025.2 note; openitems OI.4.1 deleted, new OI.4.2 (irq_in sources / irq destination).
  After 74a2864 (user: switch instance too big; chose SV interface + wrapper): new
  `dev/rtl/axil_if.sv` (interface axil_if #(ADDR_WIDTH, DATA_WIDTH), modports manager /
  subordinate, no clk/rst inside), new `dev/rtl/axil_switch_csr_wrap.sv` (IP flat ports ->
  axil_if.subordinate s00 + axil_if.manager m[4]; aresetn_out/pc_* unused);
  axil_dummy_subordinate now has ports aclk, aresetn, axil_if.subordinate s_axil (ADDR_WIDTH
  param dropped); core.sv uses axil_if s00_axil + m_axil[4], switch instance 6 lines, dummies
  3 lines. Both new files in proj_add_rtl_sources; README updated.
  User then asked: core_revision_csr also uses axil_if -> ports s_axil_aclk, s_axil_aresetn
  (names kept), axil_if.subordinate s_axil, irq_in, irq; regblock gets s_axil.awaddr/araddr[15:0];
  core.sv instance: .s_axil (m_axil[0]).
  User style rule (reset): the reset `if` stands alone; all functional logic goes inside its
  `else begin ... end` - no `end else if (...)` chained onto the reset branch. Applied in
  core_revision_csr.sv (1 s tick) and axil_dummy_subordinate.sv (bvalid, rvalid). Stored as
  rules_hdl.md rule 1.
  Interface names (user): from_cpu_<master>_axil_if (to_cpu_ for buses toward the CPU, none
  yet), no single-letter names. Renamed: wrapper ports s00 -> from_cpu_bd_axil_if, m[4] ->
  from_cpu_switch_axil_if[4]; core.sv s00_axil/m_axil -> same names; core_revision_csr and
  axil_dummy_subordinate port s_axil -> from_cpu_switch_axil_if. Stored as rules_hdl.md
  rule 2. RTL elaboration after the rename: 0 errors, same expected warnings.
  rules_hdl.md rule 3 (user): every Verilog/SV file with a module starts with
  `default_nettype none` and ends with `default_nettype wire` (interface/package-only files
  exempt). dev/rtl/fpga_top.sv now has it too (user OK), so all dev/rtl files comply.
  User kept the axil_dummy_subordinate placeholders (with the bvalid/rvalid registers needed
  for the AXI handshake) after asking why they are not static.
  RTL elaboration after all of this: 0 errors; project-RTL warnings only expected unused
  inputs (regblock *prot; core_revision_csr s_axil addr [31:16]; dummy addr/prot/wdata/wstrb).
  All of the above (axil_if, switch wrapper, interface ports, reset style, renames,
  rules_hdl.md rules 1-3, rule 13, CLAUDE.md import, fpga_top default_nettype) committed in the
  commit after 74a2864 ("RTL: AXI4-Lite interface ..."), see git log.
  Step 5 (full build) NOT started: rule 15 - ask the user to confirm openitems first (OI.1.1-1.6
  and OI.4.2 open; the plan says the user allowed the build despite OI.1.x).
  Pending suggestion to the user (no answer yet): OI.1.4 is out of date - the hwif report now
  lists 6 hardware signals (IRQ in/out, FPGA_UPTIME incr), all assigned in core_revision_csr.sv,
  so rule 10 is useful; proposed deleting OI.1.4 and keeping rule 10 unchanged.
  Vivado MCP session vivado-20261108-212436-b80108ff still running (TCL mode, no project open).
  After ac44863 (committed in the next commit, "Comments: UDP examples, switch address map"):
  include_reg_rdl.rdl - UDP summary table + compiled example
  per property; trigger comments corrected (rbuffer/wbuffer_trigger set on the buffered reg,
  pointing to the trigger, assigned at addrmap level). axil_switch_csr_wrap.sv - "Address map"
  comment section (offset / address / IP port / wrapper port / subordinate, DECERR gaps); the
  switch forwards the full address unchanged (PG453 "Address Decode"). PDF/doc map checked:
  already matches (core 0xA0010000, PLACEHOLDER[3] 0xA0020000+); open question to user whether
  the doc map entries axi_bram_ctrl_0/1 and PL_DDR (not in the BD) stay.
  axil_switch_csr_wrap.sv also got an "Access responses" comment table: core regblock returns
  OKAY with read 0 / write ignored for unused offsets 0x3C-0xFFFC and for writes to read-only
  regs (exact 16-bit decode, no aliasing; build_rdl.py has no --err-if-bad-addr/-rw), dummies
  OKAY 0xDEADBEEF, outside ranges DECERR. Open question to user: keep silent OKAY, or add
  --err-if-bad-addr and/or --err-if-bad-rw (SLVERR -> external abort on the PS) to build_rdl.py.
  Wrapper note then reworded (user: misleading) to say explicitly: no AXI error by default; to get
  SLVERR add those flags to OPTS in build_rdl.py and re-run make rdl. NOT committed yet.
  Register map change (user): MODULE_REVISION moved right after SCRATCH_REGISTER -> new map
  0x00-0x0C MODULE_NAME_0..3, 0x10 SCRATCH_REGISTER, 0x14 MODULE_REVISION, 0x18 IRQ_ENABLE,
  0x1C IRQ_PENDING, 0x20 IRQ_RAW, 0x24 IRQ_FORCE, 0x28 BUILD_TIME, 0x2C BUILD_DATE,
  0x30 BUILD_GITHASH, 0x34 JENKINS_BUILD_NUMBER, 0x38 FPGA_UPTIME (size still 0x3C). Definition
  block also moved after scratch in the .rdl. make rdl OK, all generated outputs regenerated
  (rtl decode, cheader, uvm, python, html, md, docx, pdf); hwif ports unchanged, so no RTL
  change. NOT committed yet.
  Build scripts (user): buildproj_lib_vivado_sources.tcl dissolved - the bodies of
  proj_gen_revision_rdl and proj_add_rtl/ip/constraint/bd_sources are now inline in
  proj_add_sources (buildproj_lib_vivado.tcl), each section with one INFO message; its
  `source` line removed; file removed with git rm; unused `ip_skipped` variable dropped.
  README line updated. Tcl parses (info complete = 1); not run in Vivado yet (a -tclargs
  nobuild run would also rewrite the 4 RDL value files with real build values, OI.1.1).
  Older notes above that name buildproj_lib_vivado_sources.tcl / proj_add_*_sources are
  history. NOT committed yet.
  Loops unrolled in buildproj_lib_vivado.tcl (user): IP list -> one block per IP (source,
  generate_target, INFO); axi_vip_mst_256 block commented out (no dev/ip script; user's
  choice); axil_switch_csr active. BD list -> one design_1 block (source, reset_target,
  generate_target, create_ip_run, close_bd_design, INFO). No file-exists checks any more: a
  missing IP/BD script now stops the build with a Tcl error. Report copy loop in
  proj_postpar_copy_outputproducts -> `file copy -force {*}[glob .../*.rpt] dir`. Tcl parses;
  not run in Vivado yet. Backup of the pre-unroll file in the session scratchpad. NOT
  committed yet.
  dev/builds/scripts/Makefile fixed to the current state (user; "fix, don't restore"):
  PROJECT_NAME = proj_example_zcu102 (must match buildproj_runme.tcl), PROJECT_XPR ?= newest
  ../vivado/<PROJECT_NAME>_*/<PROJECT_NAME>.xpr (folder suffix YYMMDDHHMM sorts by time) used by
  gui / export_sim_functional / export_sim_timing (was the non-existent proj_123456/proj.xpr),
  new check_project target with a clear error; rdl -> $(MAKE) -C ../../rdl rdl (venv check; was
  build_rdl.py directly, wrongly marked "not in use"); clean -> $(VIVADO_DIR)/$(PROJECT_NAME)_*
  (was prj_*, matched nothing); header list corrected (compile_simlib, build_gui, gui); .PHONY
  complete; stray "; \" and typos removed. Checked with make -n and make gui (error message).
  MODULE still loads intel/quartus/25.1.1_pro (not needed for Vivado; not changed, to ask).
  rules_hdl.md rule 4 (user): AXI bus naming - axil_if/axi_if/axis_if types, manager/subordinate
  modports, lower-case unprefixed signals in interfaces, interface names per rule 2, flat ports
  <s|m>_<axil|axi|axis>_<signal> with s_axil_aclk/s_axil_aresetn, active-low aresetn.
  Note: axil_dummy_subordinate / axil_switch_csr_wrap clock/reset ports are aclk/aresetn,
  core_revision_csr uses s_axil_aclk/s_axil_aresetn -> tracked as OI.5.1 (user provides the
  clock/reset convention), CSR naming as OI.5.2. NOT committed.
  buildproj_runme.tcl (user): banner comments (=====/-----) replaced by one line per stage,
  "# Stage N - <short title>" (user chose number + short title): 1 common functions, 2 Vivado
  functions, 3 project variables, 4 paths, 5 create project, 6 add sources, 7 project
  properties, 8 creation completed, 9 build (skipped with nobuild) with 9.1 synth/impl/bitstream,
  9.2 post-PAR exports, 9.3 copy outputs, 9.4 check status. Comments only (diff has no code
  lines); Tcl parses. Stage lines then padded with "-" to column 100 (user).
  All of the above since 0145da4 (MODULE_REVISION move + regenerated RDL outputs, build-library
  inlining/unrolling, Makefile fix, runme stage comments, rules_hdl rule 4, OI.5, switch-wrapper
  SLVERR note) committed in the next commit ("Register map, build scripts, Makefile, ...").
  Still not run in Vivado: the changed proj_add_sources / Makefile targets (offer: a
  -tclargs nobuild run via the MCP, restoring the 4 RDL value files afterwards).
  Committed: 31af331 = phase A + step 0 + this plan; 74a2864 = phase B steps 1-4 (+ rule 21,
  .gitignore .vivado-ai/ .Xil/ .DS_Store). Not committed (on purpose): submodule
  dev/tools/peakrdl pointer 0bc7b17 -> 9da2125 (user's own change, ask before committing),
  references/ (user's, keep out of git; .gitignore way still to be decided).
- 2026-11-08 Vivado MCP: registered for this project (local scope, ~/.claude.json) with
  `claude mcp add --scope local vivado -- /export/ssd_2025/Xilinx/Ross_AI/latest/vivado-mcp-server-linux-amd64-2026.9.1 --stdio-bridge --vivado-path=/export/ssd_2025/Xilinx/2025.2/Vivado/bin/vivado`
  (user chose build 2026.9.1). `claude mcp list`: vivado and claude.ai AMD Doc Search both
  Connected. Its tools (vivado_start, vivado_execute, vivado_log_messages, ...) were not loaded
  in the old session; the user restarts Claude Code to load them. Tool reference:
  /export/ssd_2025/Xilinx/vivado-ai-assistant/0.6.9/agentic-ai-suite/docs/reference/vivado-mcp-tools.md

## Phase B plan (stored 2026-11-08; resume here)
NEXT: the Vivado MCP tools work (checked 2026-11-08). Continue phase B with them (user's
instruction: "implement phase B using these MCP") at step 2 (steps 0 and 1 are done). Use the
Vivado MCP instead of Vivado batch; AMD Doc Search for docs. UPDATE: steps 0-4 done, resume at
step 5 (full build, after the rule 15 confirmation); BD address is 0xA0000000/512 KB (not
0xA0010000/256 KB, see above). Steps 1-4 committed in 74a2864.

### Phase B: integrate the core RDL in the FPGA as RTL (+ pending IRQ description texts)

#### Context
Phase A (done, uncommitted) gave `core_revision_csr_rdl` IRQ registers and an up-time counter
with hardware ports, not yet connected (OI.4.1). Today the core sits inside the block design
(`dev/bd/design_1.tcl`: module reference `core_revision_csr_ipi_0` on smartconnect_0 M01
@0xA0010000/64K, wrapper `dev/rtl/core_revision_csr_wrapper.v`). As on ppt slide 3 the user wants
the RDL block in RTL: the BD puts out an AXI-Lite port to an interconnect instantiated in RTL,
core on its first port.
Interconnect: Xilinx AXI Switch (`xilinx.com:ip:axi_switch:1.0`). Checked in Vivado 2025.2: works
for xczu9eg and Versal xcvc1902 (AXI Crossbar refused on Versal; SmartConnect in RTL has no
address parameters); every switch port needs >= 1 address range.

#### Vivado version
The AXI Switch exists only from Vivado 2025.1 (checked: not in 2024.2.1). The project moves from
2024.2 to **2025.2**: `dev/builds/scripts/Makefile` `MODULE=xilinx/vivado/2025.2`; all Vivado
batch steps below use 2025.2 (`/export/ssd_2025/Xilinx/2025.2/Vivado/bin/vivado` via the module);
the BD script is rewritten by 2025.2 (IP upgraded) in step 2. README/current_state mention 2025.2.
No testbench in phase B (user: build only).

#### Step 0: pending IRQ description texts (core_revision_csr_rdl.rdl, name = desc identical)
- IRQ_ENABLE: "Control register - interrupt enable/mask, active high: bit N = 1 enables
  interrupt N, bit N = 0 disables (masks) it. All interrupts are disabled after reset (0x0)."
  field: "Interrupt enable bits: 1 = enabled, 0 = disabled (default)"
- IRQ_PENDING: "Status register - interrupt pending, sticky bits, active high: bit N = 1 means
  interrupt N is pending (set on a rising edge of interrupt input N), 0 = not pending. Write 1 to
  clear, writing 0 has no effect. The module has a single interrupt output signal (active high):
  the OR of all pending bits whose IRQ_ENABLE bit is 1."
  field: "Interrupt pending bits: 1 = pending, 0 = not pending"
- IRQ_RAW: "Status register - raw interrupt values, active high: bit N shows the live value of
  interrupt input N (1 = input high, 0 = input low), not sticky."
  field: "Raw interrupt bits: 1 = input high, 0 = input low"
- IRQ_FORCE: "Control register - interrupt force, active high: write 1 to bit N to emulate
  interrupt N, write 0 to clear (default 0, nothing forced)."
  field: "Interrupt force bits: 1 = forced, 0 = not forced (default)"
- IRQ section comment: single active-high output `hwif_out.IRQ_PENDING.intr`, default disabled.
- `make -C dev/rdl rdl`.

#### Step 1: AXI Switch IP `dev/ip/axil_switch_csr.tcl` (rule 1)
Vivado batch (scratchpad script, part from `buildproj_runme.tcl`): `create_ip axi_switch` as
`axil_switch_csr`: NUM_SI 1, NUM_MI 4, S00 and M00-M03 protocol AXI4LITE, 32-bit addr/data,
M00 0xA0010000-0xA001FFFF (core), M01 0xA0020000-0xA002FFFF, M02 0xA0030000-0xA003FFFF,
M03 0xA0040000-0xA004FFFF (documentation PLACEHOLDER ranges), clocks 100 MHz; then
`write_ip_tcl -no_ip_version -force [get_ips axil_switch_csr] dev/ip/axil_switch_csr.tcl`.
Add `axil_switch_csr` to `ip_list` in `proj_add_ip_sources` (`buildproj_lib_vivado_sources.tcl`).

#### Step 2: BD `dev/bd/design_1.tcl` by Vivado batch + write_bd_tcl
Batch script: create project (part from buildproj_runme), add the current BD sources, source
design_1.tcl, then: delete `core_revision_csr_ipi_0` (+ its nets), smartconnect_0 NUM_MI 1,
SC_M00_AXI → PROTOCOL AXI4LITE, address segment 0xA0010000 range 256 KB (0x40000);
`validate_bd_design`, `write_bd_tcl -no_ip_version -force dev/bd/design_1.tcl`, and regenerate the
wrapper (`make_wrapper`) → copy to `dev/bd/design_1_wrapper.v` (SC_M00_AXI loses the AXI4-only
signals). The core module reference must be loadable for sourcing the old script (add current
core RTL files to the batch project first).

#### Step 3: RTL
- `dev/rtl/core_revision_csr.sv`: new ports `irq_in[31:0]` (input), `irq` (output); parameter
  `CLK_FREQ_HZ = 100_000_000`; 1 s tick counter on s_axil_aclk → `hwif_in.FPGA_UPTIME.FPGA_UPTIME.incr`;
  `hwif_in.IRQ_RAW.IRQ_RAW.next = irq_in | IRQ_FORCE value`; `hwif_in.IRQ_PENDING.IRQ_PENDING.next`
  = same; `irq = hwif_out.IRQ_PENDING.intr`; connect `.hwif_in/.hwif_out` on regs_inst; header
  description updated.
- `dev/rtl/axil_dummy_subordinate.sv` (new, module `axil_dummy_subordinate`): AXI4-Lite
  subordinate, accepts every write (ignored, BRESP OKAY) and read (RDATA 0xDEADBEEF, RRESP OKAY).
- `dev/rtl/core.sv`: design_1_wrapper (new SC_M00_AXI AXI-Lite signals, pl_clk0,
  peripheral_aresetn used) → `axil_switch_csr` S00; M00 → `core_revision_csr` (addr [15:0]),
  `irq_in = '0`, `irq` unconnected; M01-M03 → 3 × `axil_dummy_subordinate`. All on pl_clk0 /
  peripheral_aresetn.
- `git rm dev/rtl/core_revision_csr_wrapper.v`; `proj_add_rtl_sources`: remove the wrapper, add
  `axil_dummy_subordinate.sv`.
- Header "Updated" lines on every edited file. Re-read every file right before editing (12/16).

#### Step 4: docs/state
- `README.md` (BD/RTL structure, switch IP), `current_state.md`, `openitems.md`: OI.4.1 deleted
  (done), new item if anything stays open (e.g. irq output not connected to the PS).

#### Step 5: build and verify
- Full build with `buildproj_runme.tcl` (user confirmed despite open OI.1.x).
- Check: IP and BD scripts reproduce (no errors), synth/impl/bitstream OK, timing met, no
  unconnected-port / multi-driver critical warnings for the new RTL; `*_hwif.rpt` all signals
  assigned (rule 10).
- No commit until the user says so.

## Open-item review 2026-11-09 (not committed yet; last commit 3db7f3f)
- Build flow (OI.1.6): `dev/builds/scripts/Makefile` `make rdl` writes new build values with
  tclsh (proc core_revision_csr) and runs `make -C ../../rdl rdl`; `make build` depends on `rdl`;
  build_gui/gui/export_sim_* never touch dev/rdl. `buildproj_runme.tcl` options `nobuild` and
  `rdl` (any order, NOBUILD_ARG / RDL_ARG); proj_add_sources writes values + runs make rdl only
  with RDL_ARG. Tested: make rdl OK (dev/rdl restored after), option parsing 4 combinations.
- rules_hdl.md rule 5 (clock/reset): `<name>_clk` (function by default, `freq_100mhz_clk` for a
  generic clock), `<name>_reset[_n]` with the clock's name; AXI/IP port names take precedence.
  core.sv nets renamed: pl_clk0 -> system_clk, peripheral_aresetn -> system_reset_n.
- rules_hdl.md rule 6 (CSR interface): `<wrapper>_if` (type = instance name), file next to the
  wrapper; only two bundles `to_cpu` (hwif_in struct) and `from_cpu` (hwif_out struct); modports
  manager = CPU side / register block (input to_cpu, output from_cpu), subordinate = hardware
  side (output to_cpu, input from_cpu); core_revision_csr_to_cpu_t / _from_cpu_t are hand-written packed structs in
  the interface, one field per *_hwif.rpt signal named <REGISTER>_<property> (IRQ_RAW_next,
  FPGA_UPTIME_incr, IRQ_ENABLE_value, IRQ_FORCE_value, IRQ_PENDING_intr), mapped to the generated
  hwif_in/hwif_out, declared in the wrapper as hwif_in / hwif_out (generated types, in dev/rdl/generated/rtl/core_revision_csr_rdl_pkg.sv); instantiated INSIDE the wrapper, whose logic assigns
  intermediate signals (tick_1s, irq_combined) to the bundle fields; irq_in/irq stay plain
  wrapper ports. New `dev/rtl/core_revision_csr_if.sv` (in proj_add_sources); core.sv unchanged
  apart from the clock/reset rename. RTL elaboration (synth_design -rtl, throw-away project in
  the scratchpad): 0 errors, only the known unused-input warnings.
- README updated for the build flow.
- Answers 2026-11-09: interface field names <REG>_<FIELD>_<prop> (written once when equal; rule
  6); AXI errors: keep OKAY (no err flags); doc map: axi_bram_ctrl_0/1 + PL_DDR kept, described as
  virtual examples of third-party IP / PS peripheral address spaces (docs regenerated); switch
  STRATEGY stays BALANCED; Quartus module removed from the Makefile; rules.md rule 6 reworded
  (proj_add_sources source lists are per design); .launcher_data/firefox/user.js kept (PeakRDL-html
  Firefox profile for the Windows .bat launcher, real generated output); references/ in
  .gitignore; peakrdl submodule pointer 9da2125 to be committed; MCP session to be stopped after
  the build; commit after the build (with the new build values).
- nobuild run via MCP: project created, SUCCESS, 0 errors / 0 critical warnings, all 10 RTL files.
- Full build 2026-11-09 PASSED: synth/impl 0 errors, 0 critical warnings; timing met (WNS +5.059 ns,
  WHS +0.011 ns, 0 failing endpoints); LUT 5311 (1.94 %), FF 5872 (1.07 %), no BRAM/DSP. Outputs in
  dev/builds/loads/proj_example_zcu102_2611092057 (now gitignored: dev/builds/loads/* except
  .gitkeep). Vivado MCP session stopped after the build.
- buildproj_runme.tcl Stage 3 now holds USE_IP_CACHE, MAX_JOBS, MAX_THREADS (moved from
  buildproj_lib_vivado.tcl; not yet tested in a run).
- Build started 2026-11-09 (make rdl: BUILD_DATE 0x20261110, BUILD_TIME 0x015728 UTC, githash
  0x3db7f3f1), user confirmed despite OI.4.2 / OI.5.2 (rule 15).
- After commit 9f0f2ea: buildproj_lib_paths.tcl path variables renamed with a lower-case 'p' prefix
  (pBASE_DIR, pRTL_DIR, pPROJECT_DIR, pRESULTS_DIR, ...; 15 variables), all uses in
  buildproj_lib_vivado.tcl renamed; checked by sourcing the scripts in tclsh (not yet in a Vivado run).
  Makefile VIVADO_DIR is a make variable and stays. Not committed.
- Tcl proc core_revision_csr renamed core_revision_csr_refresh (lib file, Vivado lib call, Makefile rdl
  target, wrapper comment). Not committed.
- buildproj_lib_core_revision_csr.tcl renamed buildproj_lib_core_revision_csr_refresh.tcl (git mv; refs in
  buildproj_lib_vivado.tcl, Makefile, README, core_revision_csr.sv). Not committed.
- Build Makefile target rdl renamed rdl_refresh (refresh + recompile; make build depends on it); make rdl now
  only exists in dev/rdl (recompile with the current values). Refs in README, runme, vivado lib, wrapper.
  Not committed.
- OI.6.1 added: clean up the duplicate RDL refresh/generation (make rdl_refresh vs -tclargs rdl in the
  Vivado run script).
- 2026-11-10: core_revision_csr_if removed (user: not needed). `git mv dev/rtl/core_revision_csr_if.sv
  archive/core_revision_csr_if.sv`; core_revision_csr.sv drives hwif_in / reads hwif_out directly (header
  updated); import line removed from proj_add_sources (buildproj_lib_vivado.tcl); rules_hdl.md rule 6
  (CSR interface) deleted; openitems OI.5.2 text adjusted. New rules.md rule 22: unused files are moved
  to `archive/` in the project root, never deleted. Not elaborated or built yet (previous build 2026-11-09
  still had the interface). Not committed.
- 2026-11-10: dev/rdl Makefile targets renamed: `make html` -> `make html-server-start`, `make html-stop` -> `make html-server-stop` (older notes above use the old names). Not committed.
- 2026-11-10 (later): the core_revision_csr_if removal was reverted at the user's request: dev/rtl/core_revision_csr_if.sv back (git mv from archive/), core_revision_csr.sv and rules_hdl.md rule 6 restored, import line back in buildproj_lib_vivado.tcl, OI.5.2 text restored. Rules.md rule 22 (archive/) stays; archive/ is empty. The NUM_MI change in axil_switch_csr_wrap/core.sv stays. Not committed.
- 2026-11-10 (latest): core_revision_csr_if is now a module port (manager modport) of core_revision_csr, user chose "manager port, logic moves out": instance + 1 s tick + irq_in/irq + CLK_FREQ_HZ now in core.sv (subordinate side logic, irq_in tied 0, irq unconnected, OI.4.2); wrapper only maps the port to hwif_in/hwif_out (no CLK_FREQ_HZ/irq_in/irq ports); rules_hdl.md rule 6 updated; interface header updated. Not elaborated or built yet. Not committed.
- 2026-11-10 (latest): axil_switch_csr_wrap now uses system_interconnect_reset_n (BD interconnect_aresetn, released 16 clocks before peripheral_aresetn per PG164); core_revision_csr and dummies stay on system_reset_n. Rule 5 extended with the <name>_interconnect_reset_n naming. Not elaborated/built. Not committed.
- 2026-11-10 (latest): the "Updated" field (edit history / placeholder) removed from the file headers of all 26 hand-maintained files in dev/ (tcl, xdc, Makefile, py, rdl, sv); header is now SPDX, Project/Author/Created, border, Description, border. History is in git. Older notes above that say "Updated line added" are history. Backups of the old headers: scratchpad hdr_bak/. Not committed.
- 2026-11-10 (latest): git history reset at the user's request: the old .git (142 MB, last commit 9f0f2ea, no remote) moved to archive/git_old (view with: git --git-dir=archive/git_old --work-tree=. log); new empty repo on master (git init only, NOTHING committed yet, no remote). archive/ is in .gitignore (user: archive not in git); rules.md rule 22 adjusted (plain move, no git mv). dev/tools/peakrdl keeps its own .git dir (submodule entry in .gitmodules; pointer 9da2125 not registered in the new repo until it is added). Older notes citing commit hashes refer to the old history.
- 2026-11-10 (latest): all project files staged (git add, not committed) in the new repo; dev/tools/peakrdl registered with git submodule add (gitlink 9da2125, .gitmodules). .vscode/ not staged (editor setting only).
- 2026-11-10 (latest): header Author field set to wolfy-42 in all 28 hand-maintained files (re-staged). Git commit author identity not touched.
- 2026-11-10 (latest): generated/html no longer in git: dev/rdl/.gitignore (generated/html/; build_rdl.py wipes generated/ so the rule cannot sit inside html/), unstaged with git rm --cached; rules.md rule 11 and README updated. Not committed.
- 2026-11-10 (latest): personal/company names removed from committed files: sim scripts (compile_simlib, export_sim_functional, export_sim_timing, commented lines in buildproj_lib_vivado.tcl) now take the compiled-library folder from env var SIM_LIB_DIR (error if unset) and the open project via current_project (old absolute paths and pasted logs removed; Makefile header documents SIM_LIB_DIR); design_1_wrapper.v Host line -> <hostname> (Vivado rewrites it when the wrapper is regenerated); build_rdl.py log line has no $USER; notes in this file reworded. NOT done: git identity (user.name/email) and the 3 submodule commits authored with the old name. Not committed.
- 2026-11-10 (latest): local git identity of this repo set to user.name wolfy-42, user.email wolfy-42 (git config --local; global config untouched).
- 2026-11-10 (latest): rules.md rule 23 added (git identity wolfy-42 before commit/push, restore the original = remove the local override after the push). Local identity is currently set to wolfy-42 (first commit still pending); remove it after the first push.
- 2026-11-10 (latest): initial commit f3f5db0 (author wolfy-42). Remote origin = git@github.com:wolfy-42/fpga_project_template.git added; first push FAILED from the Claude session (Permission denied (publickey), no SSH key here) - push from a shell with the key: git push -u origin master. Local identity wolfy-42 stays set until the push succeeds, then remove it (rules.md rule 23).
- 2026-11-10 (latest): dev/tools/peakrdl history rewritten locally: the 3 commits with the old author/committer now wolfy-42 / wolfy-42 (hashes changed: HEAD 9da2125 -> dadbe12); backup bundle in the session scratchpad only. origin/main on GitHub still has the OLD commits: publishing needs a force push from the submodule (git push --force-with-lease origin main) with the right credentials. The superproject initial commit was amended to point at dadbe12 (not pushed yet).
- 2026-11-10 (latest): local git identity override removed at the user's request (global identity applies again); before the first push set user.name/user.email to wolfy-42 again (rules.md rule 23). Commit aca68cf keeps author wolfy-42. This note is uncommitted.
- 2026-11-10 (latest): rules.md rule 23 changed (user): project identity wolfy-42 only for the commit; restored (local override removed) right after the commit and before every push. Local override removed now; the push uses the global identity.

## Session summary 2026-11-10 (resume here)
**Git**
- New repo on `master`, one commit `aca68cf` "Initial commit" (author wolfy-42), 114 files + submodule
  `dev/tools/peakrdl` (gitlink dadbe12). Old history (142 MB) is in `archive/git_old` (git-ignored; view with
  `git --git-dir=archive/git_old --work-tree=. log`). `archive/`, `references/`, `.vscode/`, `dev/builds/loads/*`,
  `dev/builds/vivado/*`, `dev/rdl/generated/html/` are not in git.
- Remote `origin` = git@github.com:wolfy-42/fpga_project_template.git. NOT PUSHED: every push fails with
  `Permission denied (publickey)` (this computer has no key accepted for that GitHub account; needs a key or token for
  the wolfy-42 account and the repo must exist, empty). Submodule: history rewritten locally (old author -> wolfy-42);
  needs `git -C dev/tools/peakrdl push --force-with-lease origin main` once access works.
- Uncommitted now: `rules.md` (rule 23 fixed), `current_state.md` (notes). Commit them with the wolfy-42 identity
  (rule 23: set local identity before the commit, remove it right after, push with the original identity).
- Local git identity override: none (global identity applies).

**RTL / build (nothing re-elaborated or built since the last full build 2026-11-09 - run an RTL elaboration or
`-tclargs nobuild` first)**
- `core_revision_csr_if` kept, now instantiated in core.sv and a manager-modport port of `core_revision_csr`; the
  1 s tick, irq_in (tied 0) / irq (unconnected) logic moved to core.sv (no `irq_combined` signal).
- `axil_switch_csr_wrap` has `NUM_MI` parameter (error if != 4) and runs on `system_interconnect_reset_n`
  (BD `interconnect_aresetn`, released before `peripheral_aresetn`, PG164); rules_hdl.md rule 5 extended.
- Build scripts: sim scripts take the compiled library folder from env var `SIM_LIB_DIR`; make targets
  `html-server-start` / `html-server-stop` (dev/rdl); file headers have no "Updated" history, Author = wolfy-42.
- Rules: rules.md 22 (unused files -> `archive/`, never deleted), 23 (git identity); rule 11 excludes generated/html.

**Open items (openitems.md)**: OI.4.2 (irq sources/destination), OI.5.2 (CSR naming convention), OI.6.1 (duplicate RDL
refresh), OI.7.1 (complete the property list in the RDL include file; user has the list).
**Next**: fix GitHub access and push (both repos); elaborate/build the RTL; answer the open items above; optionally
clean names from the ignored folders (`dev/builds/loads`, `.vivado-ai`) and `archive/git_old`.
