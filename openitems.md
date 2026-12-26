# Open Items

Conflicts, open questions, decisions pending, or missing information for
this project. Numbered sequentially as `OI.<group>.<item>` (e.g. `OI.1.1`).
When an item is resolved, delete its entry entirely — do not mark it done,
remove it. Before running/launching a compile (synth/impl/bitstream build),
ask the user to confirm this file has no remaining open items (see rule in
`rules.md`).

## OI.4 — core_revision_csr interrupts

### OI.4.2 — Interrupt sources and the irq output destination
All hardware ports of `core_revision_csr_rdl` are now connected (phase B, 2026-11-08). Still
open: in `dev/rtl/core.sv` the 32 interrupt inputs `irq_in` are tied to 0 (only IRQ_FORCE can
raise an interrupt), and the `irq` output is not connected (for example to a PS PL-to-PS
interrupt such as `pl_ps_irq0`, which needs a BD port). `irq_in` must be synchronous to
`pl_clk0`; asynchronous sources need synchronizers. Which sources, and where does `irq` go?

## OI.5 — HDL naming conventions (user to provide)

### OI.5.2 — CSR naming convention
The user will provide the naming convention for CSRs (register blocks, registers, fields, and
the related RDL/RTL file, module and instance names) for `rules_hdl.md`. Today: RDL addrmap
`core_revision_csr_rdl` in `core_revision_csr_rdl.rdl`, generated module `core_revision_csr_rdl`,
wrapper module `core_revision_csr`, registers in upper case (e.g. `SCRATCH_REGISTER`,
`MODULE_REVISION`), register types `<name>_t` in lower case, fields in upper case. Do not rename
CSR items until the convention is given. Done 2026-11-09: the CSR hardware interface
(`<wrapper>_if`, `to_cpu` / `from_cpu`, rules_hdl.md rule 6); the rest is still open.

## OI.6 — Build scripts

### OI.6.1 — Clean up the RDL generation in the Vivado run script
The build values are refreshed and the RDL is recompiled in two places: `make rdl_refresh` in
`dev/builds/scripts/Makefile` (run by `make build`, with `tclsh`) and the `-tclargs rdl` option of
`buildproj_runme.tcl` (`RDL_ARG`, the block in `proj_add_sources` of `buildproj_lib_vivado.tcl`
that sources `buildproj_lib_core_revision_csr_refresh.tcl` and runs `make -C dev/rdl rdl`). No
make target uses `-tclargs rdl`. To be cleaned up: keep one path only (e.g. remove `RDL_ARG` and
the block from the Vivado run script, or make `make build` pass `-tclargs rdl` and drop the
Makefile refresh), then update README, the Makefile header and the script comments. Which way?

## OI.7 — RDL include file

### OI.7.1 — Complete the property list in the RDL include file
`dev/rdl/includes/include_reg_rdl.rdl` (the UDP / property include) is not complete. The user has
the list of the RDL properties to add, each with its description (comment). To do: when the user
provides the list, add the missing properties with their descriptions to the include file, in the
same style as the existing entries (UDP summary table and per-property comments), then run
`make -C dev/rdl rdl` and check that the generated outputs still build.
