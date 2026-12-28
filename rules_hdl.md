# HDL Rules

RTL/HDL coding rules for this project (SystemVerilog, Verilog, VHDL). General project rules are in
`rules.md`.

1. **The reset `if` stands alone; all functional logic goes inside its `else begin ... end`.** In a clocked block, never chain `else if (...)` onto the reset branch. Write:
   ```systemverilog
   always_ff @(posedge clk) begin
       if (!rst_n) begin
           cnt <= '0;
       end else begin
           if (cnt == MAX) begin
               cnt <= '0;
           end else begin
               cnt <= cnt + 1'b1;
           end
       end
   end
   ```
   not `end else if (cnt == MAX) begin ... end else begin ... end` directly after the reset branch.

2. **Interface ports and instances get descriptive names: `<direction>_<master>_<interface type>`.** The prefix is the bus direction relative to the CPU (`from_cpu_` for buses carrying CPU requests, `to_cpu_` for buses going toward the CPU), the middle is the source/master that drives the bus, and the suffix is the interface type name. Never use single-letter or role-only names (`s00`, `m`, `s_axil`). Examples: `from_cpu_bd_axil_if` (driven by the block design), `from_cpu_switch_axil_if[4]` (driven by the AXI switch).

3. **Every Verilog/SystemVerilog file with a module starts with `` `default_nettype none `` and ends with `` `default_nettype wire ``.** `none` turns an undeclared name (e.g. a typo in a port connection) into a compile error instead of a silent implicit 1-bit wire. `wire` at the end restores the default, because the directive carries over to every file compiled afterwards and some vendor IP/legacy Verilog relies on implicit nets. Files with only an interface or a package do not need it.

4. **AXI bus naming.**
   - Interface types: `axil_if` (AXI4-Lite, `dev/rtl/axil_if.sv`); future AXI interfaces follow the same pattern: `axi_if` (AXI4), `axis_if` (AXI4-Stream).
   - Modports: `manager` / `subordinate` — never `master` / `slave`.
   - Signals inside an interface: the AXI signal names in lower case, with no prefix (`awaddr`, `wvalid`, `rready`, ...).
   - Interface ports and instances: named by rule 2, e.g. `from_cpu_switch_axil_if`.
   - Flat AXI ports (vendor IP, generated register blocks): `<s|m>_<axil|axi|axis>_<signal>`, e.g. `s_axil_awaddr`; clock and reset `s_axil_aclk` / `s_axil_aresetn`.
   - AXI resets are active low (`aresetn`).

5. **Clock and reset naming.**
   - Clocks: `<name>_clk`, all lower case. `<name>` is the clock's function by default (`system_clk`); use the frequency, prefixed with `freq_` because an identifier cannot start with a digit (`freq_100mhz_clk`), only for a generic clock without a clear function.
   - Resets: `<name>_reset[_n]`, all lower case. `<name>` is the same as the clock the reset is synchronous to (`system_clk` -> `system_reset_n`, `freq_100mhz_clk` -> `freq_100mhz_reset_n`). The suffix `_n` marks an active-low reset; an active-high reset has no polarity suffix (`freq_100mhz_reset`).
   - Interconnect reset: a clock can have a second, separate reset for interconnect IP (AXI Switch, SmartConnect), released before the peripheral reset (Processor System Reset `interconnect_aresetn` vs `peripheral_aresetn`). It is named `<name>_interconnect_reset_n` (`system_interconnect_reset_n`); the plain `<name>_reset[_n]` is the peripheral reset.
   - Precedence: clock and reset ports of an AXI bus keep the AXI names (rule 4: `aclk` / `aresetn`, `s_axil_aclk` / `s_axil_aresetn`), and ports of vendor IP, block designs and generated blocks keep the names the IP defines (e.g. `pl_clk0`, `peripheral_aresetn`, `clk` / `rst_n`). The design's own clock and reset nets (global clocks distributed through the design) always follow this rule, even when an IP port drives them.

6. **CSR hardware signals are bundled in an interface.**
   - Name: `<CSR wrapper module>_if` (e.g. `core_revision_csr_if` for the wrapper `core_revision_csr`). The interface type, its instance and the wrapper's port have the same name (`core_revision_csr_if core_revision_csr_if ();`).
   - File: `<CSR wrapper module>_if.sv`, always in the same folder as the wrapper (e.g. `dev/rtl/core_revision_csr_if.sv`).
   - Contents: only two bundles, no other signals: `to_cpu` (hardware -> registers, the generated `hwif_in`) and `from_cpu` (registers -> hardware, the generated `hwif_out`). Each bundle is a packed struct typedef written in the interface, `<CSR wrapper module>_to_cpu_t` / `<CSR wrapper module>_from_cpu_t` (e.g. `core_revision_csr_to_cpu_t`), with one field per signal of the `*_hwif.rpt` report, named `<REGISTER>_<FIELD>_<property>` (`hwif_out.CTRL.ENABLE.value` -> `CTRL_ENABLE_value`); when the field name equals the register name, or the signal belongs to the register itself, the name is written once (`hwif_in.IRQ_RAW.IRQ_RAW.next` -> `IRQ_RAW_next`, `hwif_out.IRQ_PENDING.intr` -> `IRQ_PENDING_intr`), so every register signal is visible in the interface file. Update the interface and the wrapper mapping whenever the RDL hardware signals change.
   - Modports: `manager` = the CPU side, i.e. the register block (`input to_cpu, output from_cpu`); `subordinate` = the hardware side (`output to_cpu, input from_cpu`).
   - The interface is instantiated in the parent of the wrapper (e.g. `core.sv`) and is a port of the wrapper with the `manager` modport (`core_revision_csr_if.manager core_revision_csr_if`). The hardware logic that drives `to_cpu` and uses `from_cpu` (interrupts, tick) is in the parent, not in the wrapper, and uses intermediate signals assigned to / taken from the bundle fields (`assign core_revision_csr_if.to_cpu.FPGA_UPTIME_incr = tick_1s;`). The wrapper declares the register block's structs with the generated types as `hwif_in` / `hwif_out` (the register block's port names), and maps the bundle fields to them with one `assign` per signal, with no hardware logic of its own.

7. **Use a sub-agent for any task expected to take longer than about 10 seconds.** Hand it the goal, the files to look at and the constraints (these rules apply to its work too); the main session keeps the conversation with the user, makes no decision on the user's behalf and reports the sub-agent's result. Only actions that take less than about 10 seconds are done directly in the main session.
