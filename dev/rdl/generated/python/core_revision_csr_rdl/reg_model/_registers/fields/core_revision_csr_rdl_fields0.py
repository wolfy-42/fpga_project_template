

"""
Python Wrapper for the core_revision_csr_rdl register model

This code was generated from the PeakRDL-python package version 4.0.0

"""









from ....lib import UDPStruct
from ....lib import FieldReadOnly, FieldWriteOnly, FieldReadWrite, Field


# field definitions
    
    
class core_revision_csr_rdl_module_name_0_t_MODULE_NAME_0x14d737da8f96fe8e_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Module name characters 13-16                                       |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Module name characters 13-16</p>                                |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Module name characters 13-16"
    @property
    def rdl_desc(self) -> str:
        return "Module name characters 13-16"
    
    
    

    
    
class core_revision_csr_rdl_module_name_1_t_MODULE_NAME_0x74799ef144002cf9_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Module name characters 9-12                                        |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Module name characters 9-12</p>                                 |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Module name characters 9-12"
    @property
    def rdl_desc(self) -> str:
        return "Module name characters 9-12"
    
    
    

    
    
class core_revision_csr_rdl_module_name_2_t_MODULE_NAME_0x759142810fbed46c_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Module name characters 5-8                                         |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Module name characters 5-8</p>                                  |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Module name characters 5-8"
    @property
    def rdl_desc(self) -> str:
        return "Module name characters 5-8"
    
    
    

    
    
class core_revision_csr_rdl_module_name_3_t_MODULE_NAME_0x6b60a4b4cf9f0bd6_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Module name characters 1-4                                         |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Module name characters 1-4</p>                                  |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Module name characters 1-4"
    @property
    def rdl_desc(self) -> str:
        return "Module name characters 1-4"
    
    
    

    
    
class core_revision_csr_rdl_scratch_register_t_SCRATCH_REGISTER_0x73bafe9f7139d73d_cls(FieldReadWrite):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Scratch value                                                      |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Scratch value</p>                                               |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Scratch value"
    @property
    def rdl_desc(self) -> str:
        return "Scratch value"
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_REV_neg_0x25e2c4955becea9f_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Revision number                                                    |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Revision number</p>                                             |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Revision number"
    @property
    def rdl_desc(self) -> str:
        return "Revision number"
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_MINOR_neg_0x1030c6cc9714f3e8_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Minor version number                                               |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Minor version number</p>                                        |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Minor version number"
    @property
    def rdl_desc(self) -> str:
        return "Minor version number"
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x5e3b1cab86047b64_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Major version number                                               |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Major version number</p>                                        |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Major version number"
    @property
    def rdl_desc(self) -> str:
        return "Major version number"
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_ID_0x298db8479d8914ef_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Reg block ID                                                       |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Reg block ID</p>                                                |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Reg block ID"
    @property
    def rdl_desc(self) -> str:
        return "Reg block ID"
    
    
    

    
    
class core_revision_csr_rdl_irq_enable_t_IRQ_ENABLE_0x10363145a69f6c30_cls(FieldReadWrite):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Interrupt enable bits: 1 = enabled, 0 = disabled (default)         |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Interrupt enable bits: 1 = enabled, 0 = disabled (default)</p>  |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Interrupt enable bits: 1 = enabled, 0 = disabled (default)"
    @property
    def rdl_desc(self) -> str:
        return "Interrupt enable bits: 1 = enabled, 0 = disabled (default)"
    
    
    

    
    
class core_revision_csr_rdl_irq_pending_t_IRQ_PENDING_neg_0x522b65e9d5c5b038_cls(FieldReadWrite):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Interrupt pending bits: 1 = pending, 0 = not pending               |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Interrupt pending bits: 1 = pending, 0 = not pending</p>        |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Interrupt pending bits: 1 = pending, 0 = not pending"
    @property
    def rdl_desc(self) -> str:
        return "Interrupt pending bits: 1 = pending, 0 = not pending"
    
    
    

    
    
class core_revision_csr_rdl_irq_raw_t_IRQ_RAW_neg_0x3770ab960235cf41_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Raw interrupt bits: 1 = input high, 0 = input low                  |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Raw interrupt bits: 1 = input high, 0 = input low</p>           |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Raw interrupt bits: 1 = input high, 0 = input low"
    @property
    def rdl_desc(self) -> str:
        return "Raw interrupt bits: 1 = input high, 0 = input low"
    
    
    

    
    
class core_revision_csr_rdl_irq_force_t_IRQ_FORCE_neg_0x16ea3d9b4a983475_cls(FieldReadWrite):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Interrupt force bits: 1 = forced, 0 = not forced (default)         |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Interrupt force bits: 1 = forced, 0 = not forced (default)</p>  |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Interrupt force bits: 1 = forced, 0 = not forced (default)"
    @property
    def rdl_desc(self) -> str:
        return "Interrupt force bits: 1 = forced, 0 = not forced (default)"
    
    
    

    
    
class core_revision_csr_rdl_build_time_t_BUILD_TIME_0x6051d9f5e4a36eec_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Build time                                                         |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Build time</p>                                                  |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Build time"
    @property
    def rdl_desc(self) -> str:
        return "Build time"
    
    
    

    
    
class core_revision_csr_rdl_build_date_t_BUILD_DATE_neg_0x8cea0dabe7794ec_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Build date                                                         |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Build date</p>                                                  |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Build date"
    @property
    def rdl_desc(self) -> str:
        return "Build date"
    
    
    

    
    
class core_revision_csr_rdl_build_githash_t_BUILD_GITHASH_neg_0x58bd559f228d241f_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Git hash                                                           |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Git hash</p>                                                    |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Git hash"
    @property
    def rdl_desc(self) -> str:
        return "Git hash"
    
    
    

    
    
class core_revision_csr_rdl_jenkins_build_number_t_JENKINS_BUILD_NUMBER_0x51a064124dcc04b9_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Jenkins build number                                               |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Jenkins build number</p>                                        |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Jenkins build number"
    @property
    def rdl_desc(self) -> str:
        return "Jenkins build number"
    
    
    

    
    
class core_revision_csr_rdl_fpga_uptime_t_FPGA_UPTIME_neg_0x6e5f595abcf9ba4f_cls(FieldReadOnly):
    """
    Class to represent a register field in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Up-time in seconds                                                 |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Up-time in seconds</p>                                          |
    +--------------+-------------------------------------------------------------------------+
    """
    __slots__ : list[str] = []

    

    
    

    @property
    def rdl_name(self) -> str:
        return "Up-time in seconds"
    @property
    def rdl_desc(self) -> str:
        return "Up-time in seconds"
    
    
    


if __name__ == '__main__':
    pass