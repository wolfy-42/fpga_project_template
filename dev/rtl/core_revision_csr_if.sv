//--------------------------------------------------------------------------------------------------
//
// SPDX-License-Identifier: Apache-2.0 OR MIT
//
// Project      : FPGA Project Template
// Author       : wolfy-42
// Created      : 2026-11-09
//--------------------------------------------------------------------------------------------------
// Description  : CSR hardware interface of core_revision_csr (rules_hdl.md rule 6). to_cpu /
//                from_cpu list the hardware signals of the register block generated from
//                dev/rdl/modules/core_revision_csr_rdl.rdl, one field per signal named after the
//                register (see dev/rdl/generated/rtl/core_revision_csr_rdl_hwif.rpt). The wrapper
//                maps them to the register block's hwif_in / hwif_out structs. Update this file, the
//                wrapper and the hardware logic when the RDL hardware signals change.
//                Modports: manager = the CPU side (the register block, reads to_cpu and drives
//                from_cpu), subordinate = the hardware side (drives to_cpu and uses from_cpu).
//                Instantiated in the parent (core.sv); the wrapper core_revision_csr has it as a port
//                (manager modport), the parent's hardware logic drives to_cpu and uses from_cpu.
//--------------------------------------------------------------------------------------------------

interface core_revision_csr_if;
    // hardware -> registers (read by the CPU); register block hwif_in
    typedef struct packed {
        logic [31:0]    IRQ_RAW_next;       // hwif_in.IRQ_RAW.IRQ_RAW.next              : live interrupt inputs
        logic [31:0]    IRQ_PENDING_next;   // hwif_in.IRQ_PENDING.IRQ_PENDING.next      : interrupt inputs (sticky on rising edge)
        logic           FPGA_UPTIME_incr;   // hwif_in.FPGA_UPTIME.FPGA_UPTIME.incr      : 1-second tick
    } core_revision_csr_to_cpu_t;

    // registers (written by the CPU) -> hardware; register block hwif_out
    typedef struct packed {
        logic [31:0]    IRQ_ENABLE_value;   // hwif_out.IRQ_ENABLE.IRQ_ENABLE.value      : interrupt enable bits
        logic [31:0]    IRQ_FORCE_value;    // hwif_out.IRQ_FORCE.IRQ_FORCE.value        : software interrupt force bits
        logic           IRQ_PENDING_intr;   // hwif_out.IRQ_PENDING.intr                 : OR of the enabled pending bits
    } core_revision_csr_from_cpu_t;

    core_revision_csr_to_cpu_t      to_cpu;
    core_revision_csr_from_cpu_t    from_cpu;

    // CPU side: the register block
    modport manager     (input  to_cpu, output from_cpu);
    // hardware side: the logic driving and using the registers
    modport subordinate (output to_cpu, input  from_cpu);
endinterface
