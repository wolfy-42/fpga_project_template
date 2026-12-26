

"""
Python Wrapper for the core_revision_csr_rdl register model

This code was generated from the PeakRDL-python package version 4.0.0

"""









from ....lib import UDPStruct
from ....lib import FieldReadOnly, FieldWriteOnly, FieldReadWrite, Field


# field definitions
    
    
class core_revision_csr_rdl_module_name_0_t_MODULE_NAME_0xa260838a9f3c192_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_module_name_1_t_MODULE_NAME_neg_0x33fc429312781b87_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_module_name_2_t_MODULE_NAME_0x5506a9ff39bd2942_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_module_name_3_t_MODULE_NAME_neg_0x4ebf2cdb7184d288_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_scratch_register_t_SCRATCH_REGISTER_neg_0x395b09b6cf3254c0_cls(FieldReadWrite):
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
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_REV_0x61ae1efc155008d_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_MINOR_0x331e8f7ce1eeb066_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x42167e19b6460d02_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_module_revision_t_VERSION_ID_neg_0x7db5b876ed907819_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_irq_enable_t_IRQ_ENABLE_0x315025ac2b300485_cls(FieldReadWrite):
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
    
    
    

    
    
class core_revision_csr_rdl_irq_pending_t_IRQ_PENDING_neg_0x68a593d756f63233_cls(FieldReadWrite):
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
    
    
    

    
    
class core_revision_csr_rdl_irq_raw_t_IRQ_RAW_neg_0x2ee336e931930ff5_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_irq_force_t_IRQ_FORCE_0x7068ce26c288f6a4_cls(FieldReadWrite):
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
    
    
    

    
    
class core_revision_csr_rdl_build_time_t_BUILD_TIME_neg_0x2b94ca7d399b6145_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_build_date_t_BUILD_DATE_neg_0x2c1400367a0b4fa8_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_build_githash_t_BUILD_GITHASH_neg_0x2472b5efd45c0a77_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_jenkins_build_number_t_JENKINS_BUILD_NUMBER_neg_0x9ad90c9964b73bd_cls(FieldReadOnly):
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
    
    
    

    
    
class core_revision_csr_rdl_fpga_uptime_t_FPGA_UPTIME_neg_0x75482520c4c278e4_cls(FieldReadOnly):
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