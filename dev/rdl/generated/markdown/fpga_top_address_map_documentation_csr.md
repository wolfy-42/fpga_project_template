<!---
Markdown description for SystemRDL register map.

Don't override. Generated from: fpga_top_address_map_documentation_csr_rdl
  - includes/include_reg_rdl.rdl
  - modules/core_revision_csr_rdl.rdl
  - fpga_top_address_map_documentation_csr/fpga_top_address_map_documentation_csr_rdl.rdl
-->

## fpga_top_address_map_documentation_csr_rdl address map

- Absolute Address: 0x0
- Base Offset: 0x0
- Size: 0x2400000000

<p>System-level address map of the FPGA, used for the full-chip documentation.</p>

|   Offset   |      Identifier     |                                                                       Name                                                                       |
|------------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
|0x00A0010000|core_revision_csr_rdl|                                  64 KB: AXI4 Lite registers with the revision and build information of the FPGA.                                 |
|0x00A0020000|    PLACEHOLDER[0]   |                                 64 KB each (3 ranges): address ranges reserved after the Core Revision CSR block.                                |
|0x00A0030000|    PLACEHOLDER[1]   |                                 64 KB each (3 ranges): address ranges reserved after the Core Revision CSR block.                                |
|0x00A0040000|    PLACEHOLDER[2]   |                                 64 KB each (3 ranges): address ranges reserved after the Core Revision CSR block.                                |
|0x1000000000|   axi_bram_ctrl_0   |          128 KB: example (virtual, not in the design) of a third-party IP or PS peripheral address space: the first AXI BRAM controller.         |
|0x1100000000|   axi_bram_ctrl_1   |          1 MB: example (virtual, not in the design) of a third-party IP or PS peripheral address space: the second AXI BRAM controller.          |
|0x2000000000|        PL_DDR       |16 GB: example (virtual, not in the design) of a third-party IP or PS peripheral address space: the DDR memory attached to the programmable logic.|

## core_revision_csr_rdl address map

- Absolute Address: 0xA0010000
- Base Offset: 0xA0010000
- Size: 0x3C

<p>64 KB: AXI4 Lite registers with the revision and build information of the FPGA.</p>

|Offset|     Identifier     |                                                                                                                                                                Name                                                                                                                                                               |
|------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0x00 |    MODULE_NAME_0   |                                                                                                                                ASCII module name, characters 13-16 (last character in bits [7:0]).                                                                                                                                |
| 0x04 |    MODULE_NAME_1   |                                                                                                                                                ASCII module name, characters 9-12.                                                                                                                                                |
| 0x08 |    MODULE_NAME_2   |                                                                                                                                                 ASCII module name, characters 5-8.                                                                                                                                                |
| 0x0C |    MODULE_NAME_3   |                                                                                                            ASCII module name, characters 1-4 (first character in bits [31:24]). Null padded to 16 characters in total.                                                                                                            |
| 0x10 |  SCRATCH_REGISTER  |                                                                                                                                         Scratch register for software read/write testing.                                                                                                                                         |
| 0x14 |   MODULE_REVISION  |                                                                                                       Module revision. The core/top module holds the FPGA revision; a lower-level module holds the revision of that module.                                                                                                       |
| 0x18 |     IRQ_ENABLE     |                                                                                Control register - interrupt enable/mask, active high: bit N = 1 enables interrupt N, bit N = 0 disables (masks) it. All interrupts are disabled after reset (0x0).                                                                                |
| 0x1C |     IRQ_PENDING    |Status register - interrupt pending, sticky bits, active high: bit N = 1 means interrupt N is pending (set on a rising edge of interrupt input N), 0 = not pending. Write 1 to clear, writing 0 has no effect. The module has a single interrupt output signal (active high): the OR of all pending bits whose IRQ_ENABLE bit is 1.|
| 0x20 |       IRQ_RAW      |                                                                                         Status register - raw interrupt values, active high: bit N shows the live value of interrupt input N (1 = input high, 0 = input low), not sticky.                                                                                         |
| 0x24 |      IRQ_FORCE     |                                                                                              Control register - interrupt force, active high: write 1 to bit N to emulate interrupt N, write 0 to clear (default 0, nothing forced).                                                                                              |
| 0x28 |     BUILD_TIME     |                                                                                                                                                          FPGA build time                                                                                                                                                          |
| 0x2C |     BUILD_DATE     |                                                                                                                                                          FPGA build date                                                                                                                                                          |
| 0x30 |    BUILD_GITHASH   |                                                                                                                                                   Git commit hash (top 32 bits)                                                                                                                                                   |
| 0x34 |JENKINS_BUILD_NUMBER|                                                                                                                            Build number from Jenkins automation environment. 0 indicates manual build.                                                                                                                            |
| 0x38 |     FPGA_UPTIME    |                                                                                                                                               FPGA up-time in seconds, incrementing.                                                                                                                                              |

### MODULE_NAME_0 register

- Absolute Address: 0xA0010000
- Base Offset: 0x0
- Size: 0x4

<p>ASCII module name, characters 13-16 (last character in bits [7:0]).</p>

|Bits| Identifier|Access|Reset|            Name            |
|----|-----------|------|-----|----------------------------|
|31:0|MODULE_NAME|   r  | 0x0 |Module name characters 13-16|

#### MODULE_NAME field

<p>Module name characters 13-16</p>

### MODULE_NAME_1 register

- Absolute Address: 0xA0010004
- Base Offset: 0x4
- Size: 0x4

<p>ASCII module name, characters 9-12.</p>

|Bits| Identifier|Access|Reset|            Name           |
|----|-----------|------|-----|---------------------------|
|31:0|MODULE_NAME|   r  | 0x0 |Module name characters 9-12|

#### MODULE_NAME field

<p>Module name characters 9-12</p>

### MODULE_NAME_2 register

- Absolute Address: 0xA0010008
- Base Offset: 0x8
- Size: 0x4

<p>ASCII module name, characters 5-8.</p>

|Bits| Identifier|Access|Reset|           Name           |
|----|-----------|------|-----|--------------------------|
|31:0|MODULE_NAME|   r  | 0x0 |Module name characters 5-8|

#### MODULE_NAME field

<p>Module name characters 5-8</p>

### MODULE_NAME_3 register

- Absolute Address: 0xA001000C
- Base Offset: 0xC
- Size: 0x4

<p>ASCII module name, characters 1-4 (first character in bits [31:24]). Null padded to 16 characters in total.</p>

|Bits| Identifier|Access|   Reset  |           Name           |
|----|-----------|------|----------|--------------------------|
|31:0|MODULE_NAME|   r  |0x636F7265|Module name characters 1-4|

#### MODULE_NAME field

<p>Module name characters 1-4</p>

### SCRATCH_REGISTER register

- Absolute Address: 0xA0010010
- Base Offset: 0x10
- Size: 0x4

<p>Scratch register for software read/write testing.</p>

|Bits|   Identifier   |Access|   Reset  |     Name    |
|----|----------------|------|----------|-------------|
|31:0|SCRATCH_REGISTER|  rw  |0x12345678|Scratch value|

#### SCRATCH_REGISTER field

<p>Scratch value</p>

### MODULE_REVISION register

- Absolute Address: 0xA0010014
- Base Offset: 0x14
- Size: 0x4

<p>Module revision. The core/top module holds the FPGA revision; a lower-level module holds the revision of that module.</p>

| Bits|  Identifier |Access|Reset|        Name        |
|-----|-------------|------|-----|--------------------|
| 7:0 | VERSION_REV |   r  | 0x0 |   Revision number  |
| 15:8|VERSION_MINOR|   r  | 0x0 |Minor version number|
|23:16|VERSION_MAJOR|   r  | 0x1 |Major version number|
|31:24|  VERSION_ID |   r  | 0x1 |    Reg block ID    |

#### VERSION_REV field

<p>Revision number</p>

#### VERSION_MINOR field

<p>Minor version number</p>

#### VERSION_MAJOR field

<p>Major version number</p>

#### VERSION_ID field

<p>Reg block ID</p>

### IRQ_ENABLE register

- Absolute Address: 0xA0010018
- Base Offset: 0x18
- Size: 0x4

<p>Control register - interrupt enable/mask, active high: bit N = 1 enables interrupt N, bit N = 0 disables (masks) it. All interrupts are disabled after reset (0x0).</p>

|Bits|Identifier|Access|Reset|                           Name                           |
|----|----------|------|-----|----------------------------------------------------------|
|31:0|IRQ_ENABLE|  rw  | 0x0 |Interrupt enable bits: 1 = enabled, 0 = disabled (default)|

#### IRQ_ENABLE field

<p>Interrupt enable bits: 1 = enabled, 0 = disabled (default)</p>

### IRQ_PENDING register

- Absolute Address: 0xA001001C
- Base Offset: 0x1C
- Size: 0x4

<p>Status register - interrupt pending, sticky bits, active high: bit N = 1 means interrupt N is pending (set on a rising edge of interrupt input N), 0 = not pending. Write 1 to clear, writing 0 has no effect. The module has a single interrupt output signal (active high): the OR of all pending bits whose IRQ_ENABLE bit is 1.</p>

|Bits| Identifier|  Access |Reset|                        Name                        |
|----|-----------|---------|-----|----------------------------------------------------|
|31:0|IRQ_PENDING|rw, woclr| 0x0 |Interrupt pending bits: 1 = pending, 0 = not pending|

#### IRQ_PENDING field

<p>Interrupt pending bits: 1 = pending, 0 = not pending</p>

### IRQ_RAW register

- Absolute Address: 0xA0010020
- Base Offset: 0x20
- Size: 0x4

<p>Status register - raw interrupt values, active high: bit N shows the live value of interrupt input N (1 = input high, 0 = input low), not sticky.</p>

|Bits|Identifier|Access|Reset|                       Name                      |
|----|----------|------|-----|-------------------------------------------------|
|31:0|  IRQ_RAW |   r  | 0x0 |Raw interrupt bits: 1 = input high, 0 = input low|

#### IRQ_RAW field

<p>Raw interrupt bits: 1 = input high, 0 = input low</p>

### IRQ_FORCE register

- Absolute Address: 0xA0010024
- Base Offset: 0x24
- Size: 0x4

<p>Control register - interrupt force, active high: write 1 to bit N to emulate interrupt N, write 0 to clear (default 0, nothing forced).</p>

|Bits|Identifier|Access|Reset|                           Name                           |
|----|----------|------|-----|----------------------------------------------------------|
|31:0| IRQ_FORCE|  rw  | 0x0 |Interrupt force bits: 1 = forced, 0 = not forced (default)|

#### IRQ_FORCE field

<p>Interrupt force bits: 1 = forced, 0 = not forced (default)</p>

### BUILD_TIME register

- Absolute Address: 0xA0010028
- Base Offset: 0x28
- Size: 0x4

<p>FPGA build time</p>

|Bits|Identifier|Access| Reset |   Name   |
|----|----------|------|-------|----------|
|23:0|BUILD_TIME|   r  |0x15728|Build time|

#### BUILD_TIME field

<p>Build time</p>

### BUILD_DATE register

- Absolute Address: 0xA001002C
- Base Offset: 0x2C
- Size: 0x4

<p>FPGA build date</p>

|Bits|Identifier|Access|   Reset  |   Name   |
|----|----------|------|----------|----------|
|31:0|BUILD_DATE|   r  |0x20261110|Build date|

#### BUILD_DATE field

<p>Build date</p>

### BUILD_GITHASH register

- Absolute Address: 0xA0010030
- Base Offset: 0x30
- Size: 0x4

<p>Git commit hash (top 32 bits)</p>

|Bits|  Identifier |Access|   Reset  |  Name  |
|----|-------------|------|----------|--------|
|31:0|BUILD_GITHASH|   r  |0x3DB7F3F1|Git hash|

#### BUILD_GITHASH field

<p>Git hash</p>

### JENKINS_BUILD_NUMBER register

- Absolute Address: 0xA0010034
- Base Offset: 0x34
- Size: 0x4

<p>Build number from Jenkins automation environment. 0 indicates manual build.</p>

|Bits|     Identifier     |Access|Reset|        Name        |
|----|--------------------|------|-----|--------------------|
|31:0|JENKINS_BUILD_NUMBER|   r  | 0x0 |Jenkins build number|

#### JENKINS_BUILD_NUMBER field

<p>Jenkins build number</p>

### FPGA_UPTIME register

- Absolute Address: 0xA0010038
- Base Offset: 0x38
- Size: 0x4

<p>FPGA up-time in seconds, incrementing.</p>

|Bits| Identifier|Access|Reset|       Name       |
|----|-----------|------|-----|------------------|
|31:0|FPGA_UPTIME|   r  | 0x0 |Up-time in seconds|

#### FPGA_UPTIME field

<p>Up-time in seconds</p>

## PLACEHOLDER memory

- Absolute Address: 0xA0020000
- Base Offset: 0xA0020000
- Size: 0x10000
- Array Dimensions: [3]
- Array Stride: 0x10000
- Total Size: 0x30000

<p>64 KB each (3 ranges): address ranges reserved after the Core Revision CSR block.</p>

No supported members.


## PLACEHOLDER memory

- Absolute Address: 0xA0030000
- Base Offset: 0xA0020000
- Size: 0x10000
- Array Dimensions: [3]
- Array Stride: 0x10000
- Total Size: 0x30000

<p>64 KB each (3 ranges): address ranges reserved after the Core Revision CSR block.</p>

No supported members.


## PLACEHOLDER memory

- Absolute Address: 0xA0040000
- Base Offset: 0xA0020000
- Size: 0x10000
- Array Dimensions: [3]
- Array Stride: 0x10000
- Total Size: 0x30000

<p>64 KB each (3 ranges): address ranges reserved after the Core Revision CSR block.</p>

No supported members.


## axi_bram_ctrl_0 memory

- Absolute Address: 0x1000000000
- Base Offset: 0x1000000000
- Size: 0x20000

<p>128 KB: example (virtual, not in the design) of a third-party IP or PS peripheral address space: the first AXI BRAM controller.</p>

No supported members.


## axi_bram_ctrl_1 memory

- Absolute Address: 0x1100000000
- Base Offset: 0x1100000000
- Size: 0x100000

<p>1 MB: example (virtual, not in the design) of a third-party IP or PS peripheral address space: the second AXI BRAM controller.</p>

No supported members.


## PL_DDR memory

- Absolute Address: 0x2000000000
- Base Offset: 0x2000000000
- Size: 0x400000000

<p>16 GB: example (virtual, not in the design) of a third-party IP or PS peripheral address space: the DDR memory attached to the programmable logic.</p>

No supported members.

