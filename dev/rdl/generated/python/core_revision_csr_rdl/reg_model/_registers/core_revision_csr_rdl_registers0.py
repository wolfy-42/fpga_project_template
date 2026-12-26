

"""
Python Wrapper for the core_revision_csr_rdl register model

This code was generated from the PeakRDL-python package version 4.0.0

"""










from typing import Iterator
from typing import Union
from typing import overload
from typing import Literal
from typing import Any
from typing import NoReturn
from typing import Type

from ...lib import Node, NodeArray, Base
from ...lib import UDPStruct

from ...lib import Memory
from ...lib import AddressMap
from ...lib import RegFile
from ...lib import MemoryReadOnly, MemoryWriteOnly, MemoryReadWrite
from ...lib import Reg, RegArray
from ...lib import RegReadOnly, RegWriteOnly, RegReadWrite
from ...lib import RegReadOnlyArray, RegWriteOnlyArray, RegReadWriteArray
from ...lib import ReadableMemory, WritableMemory
from ...lib import FieldReadOnly, FieldWriteOnly, FieldReadWrite, Field

from ...lib import FieldSizeProps, FieldMiscProps






from .fields import core_revision_csr_rdl_module_name_0_t_MODULE_NAME_0xa260838a9f3c192_cls
from .fields import core_revision_csr_rdl_module_name_1_t_MODULE_NAME_neg_0x33fc429312781b87_cls
from .fields import core_revision_csr_rdl_module_name_2_t_MODULE_NAME_0x5506a9ff39bd2942_cls
from .fields import core_revision_csr_rdl_module_name_3_t_MODULE_NAME_neg_0x4ebf2cdb7184d288_cls
from .fields import core_revision_csr_rdl_scratch_register_t_SCRATCH_REGISTER_neg_0x395b09b6cf3254c0_cls
from .fields import core_revision_csr_rdl_module_revision_t_VERSION_REV_0x61ae1efc155008d_cls
from .fields import core_revision_csr_rdl_module_revision_t_VERSION_MINOR_0x331e8f7ce1eeb066_cls
from .fields import core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x42167e19b6460d02_cls
from .fields import core_revision_csr_rdl_module_revision_t_VERSION_ID_neg_0x7db5b876ed907819_cls
from .fields import core_revision_csr_rdl_irq_enable_t_IRQ_ENABLE_0x315025ac2b300485_cls
from .fields import core_revision_csr_rdl_irq_pending_t_IRQ_PENDING_neg_0x68a593d756f63233_cls
from .fields import core_revision_csr_rdl_irq_raw_t_IRQ_RAW_neg_0x2ee336e931930ff5_cls
from .fields import core_revision_csr_rdl_irq_force_t_IRQ_FORCE_0x7068ce26c288f6a4_cls
from .fields import core_revision_csr_rdl_build_time_t_BUILD_TIME_neg_0x2b94ca7d399b6145_cls
from .fields import core_revision_csr_rdl_build_date_t_BUILD_DATE_neg_0x2c1400367a0b4fa8_cls
from .fields import core_revision_csr_rdl_build_githash_t_BUILD_GITHASH_neg_0x2472b5efd45c0a77_cls
from .fields import core_revision_csr_rdl_jenkins_build_number_t_JENKINS_BUILD_NUMBER_neg_0x9ad90c9964b73bd_cls
from .fields import core_revision_csr_rdl_fpga_uptime_t_FPGA_UPTIME_neg_0x75482520c4c278e4_cls

# register definitions
    
    
class core_revision_csr_rdl_module_name_0_t_0x6da50e36c4583f03_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      ASCII module name, characters 13-16 (last character in bits        |
    |              |      [7:0]).                                                            |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>ASCII module name, characters 13-16 (last character in bits     |
    |              |      [7:0]).</p>                                                        |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__MODULE_NAME']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__MODULE_NAME:core_revision_csr_rdl_module_name_0_t_MODULE_NAME_0xa260838a9f3c192_cls = core_revision_csr_rdl_module_name_0_t_MODULE_NAME_0xa260838a9f3c192_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.MODULE_NAME',
            inst_name='MODULE_NAME',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,MODULE_NAME : int,) -> int:
        return super().register_value(MODULE_NAME=MODULE_NAME,)
    

    

    

    # build the properties for the fields
    
    @property
    def MODULE_NAME(self) -> core_revision_csr_rdl_module_name_0_t_MODULE_NAME_0xa260838a9f3c192_cls:
        """
        Property to access MODULE_NAME field of the register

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
        return self.__MODULE_NAME

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'MODULE_NAME':'MODULE_NAME',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_module_name_0_t_MODULE_NAME_0xa260838a9f3c192_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "ASCII module name, characters 13-16 (last character in bits [7:0])."
    @property
    def rdl_desc(self) -> str:
        return "ASCII module name, characters 13-16 (last character in bits [7:0])."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.MODULE_NAME
        
        
    

    
    
class core_revision_csr_rdl_module_name_1_t_0x637f267aaf36b145_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      ASCII module name, characters 9-12.                                |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>ASCII module name, characters 9-12.</p>                         |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__MODULE_NAME']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__MODULE_NAME:core_revision_csr_rdl_module_name_1_t_MODULE_NAME_neg_0x33fc429312781b87_cls = core_revision_csr_rdl_module_name_1_t_MODULE_NAME_neg_0x33fc429312781b87_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.MODULE_NAME',
            inst_name='MODULE_NAME',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,MODULE_NAME : int,) -> int:
        return super().register_value(MODULE_NAME=MODULE_NAME,)
    

    

    

    # build the properties for the fields
    
    @property
    def MODULE_NAME(self) -> core_revision_csr_rdl_module_name_1_t_MODULE_NAME_neg_0x33fc429312781b87_cls:
        """
        Property to access MODULE_NAME field of the register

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
        return self.__MODULE_NAME

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'MODULE_NAME':'MODULE_NAME',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_module_name_1_t_MODULE_NAME_neg_0x33fc429312781b87_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "ASCII module name, characters 9-12."
    @property
    def rdl_desc(self) -> str:
        return "ASCII module name, characters 9-12."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.MODULE_NAME
        
        
    

    
    
class core_revision_csr_rdl_module_name_2_t_neg_0x321f1823d6bd35b_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      ASCII module name, characters 5-8.                                 |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>ASCII module name, characters 5-8.</p>                          |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__MODULE_NAME']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__MODULE_NAME:core_revision_csr_rdl_module_name_2_t_MODULE_NAME_0x5506a9ff39bd2942_cls = core_revision_csr_rdl_module_name_2_t_MODULE_NAME_0x5506a9ff39bd2942_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.MODULE_NAME',
            inst_name='MODULE_NAME',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,MODULE_NAME : int,) -> int:
        return super().register_value(MODULE_NAME=MODULE_NAME,)
    

    

    

    # build the properties for the fields
    
    @property
    def MODULE_NAME(self) -> core_revision_csr_rdl_module_name_2_t_MODULE_NAME_0x5506a9ff39bd2942_cls:
        """
        Property to access MODULE_NAME field of the register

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
        return self.__MODULE_NAME

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'MODULE_NAME':'MODULE_NAME',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_module_name_2_t_MODULE_NAME_0x5506a9ff39bd2942_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "ASCII module name, characters 5-8."
    @property
    def rdl_desc(self) -> str:
        return "ASCII module name, characters 5-8."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.MODULE_NAME
        
        
    

    
    
class core_revision_csr_rdl_module_name_3_t_0x759bfa76fefea3f9_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      ASCII module name, characters 1-4 (first character in bits         |
    |              |      [31:24]). Null padded to 16 characters in total.                   |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>ASCII module name, characters 1-4 (first character in bits      |
    |              |      [31:24]). Null padded to 16 characters in total.</p>               |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__MODULE_NAME']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__MODULE_NAME:core_revision_csr_rdl_module_name_3_t_MODULE_NAME_neg_0x4ebf2cdb7184d288_cls = core_revision_csr_rdl_module_name_3_t_MODULE_NAME_neg_0x4ebf2cdb7184d288_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=1668248165,
                is_volatile=False),
            logger_handle=logger_handle+'.MODULE_NAME',
            inst_name='MODULE_NAME',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,MODULE_NAME : int,) -> int:
        return super().register_value(MODULE_NAME=MODULE_NAME,)
    

    

    

    # build the properties for the fields
    
    @property
    def MODULE_NAME(self) -> core_revision_csr_rdl_module_name_3_t_MODULE_NAME_neg_0x4ebf2cdb7184d288_cls:
        """
        Property to access MODULE_NAME field of the register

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
        return self.__MODULE_NAME

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'MODULE_NAME':'MODULE_NAME',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_module_name_3_t_MODULE_NAME_neg_0x4ebf2cdb7184d288_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "ASCII module name, characters 1-4 (first character in bits [31:24]). Null padded to 16 characters in total."
    @property
    def rdl_desc(self) -> str:
        return "ASCII module name, characters 1-4 (first character in bits [31:24]). Null padded to 16 characters in total."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.MODULE_NAME
        
        
    

    
    
class core_revision_csr_rdl_scratch_register_t_0x591d0598d4015c66_cls(RegReadWrite):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Scratch register for software read/write testing.                  |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Scratch register for software read/write testing.</p>           |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__SCRATCH_REGISTER']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,MemoryReadWrite]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__SCRATCH_REGISTER:core_revision_csr_rdl_scratch_register_t_SCRATCH_REGISTER_neg_0x395b09b6cf3254c0_cls = core_revision_csr_rdl_scratch_register_t_SCRATCH_REGISTER_neg_0x395b09b6cf3254c0_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=305419896,
                is_volatile=False),
            logger_handle=logger_handle+'.SCRATCH_REGISTER',
            inst_name='SCRATCH_REGISTER',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,SCRATCH_REGISTER : int,) -> int:
        return super().register_value(SCRATCH_REGISTER=SCRATCH_REGISTER,)
    

    

    
         
            
    def write_all_fields_without_read( # type: ignore[override]
        self, *,SCRATCH_REGISTER : int,) -> None:
        return super().write_all_fields_without_read(SCRATCH_REGISTER=SCRATCH_REGISTER,)
         
    

    # build the properties for the fields
    
    @property
    def SCRATCH_REGISTER(self) -> core_revision_csr_rdl_scratch_register_t_SCRATCH_REGISTER_neg_0x395b09b6cf3254c0_cls:
        """
        Property to access SCRATCH_REGISTER field of the register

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
        return self.__SCRATCH_REGISTER

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'SCRATCH_REGISTER':'SCRATCH_REGISTER',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_scratch_register_t_SCRATCH_REGISTER_neg_0x395b09b6cf3254c0_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Scratch register for software read/write testing."
    @property
    def rdl_desc(self) -> str:
        return "Scratch register for software read/write testing."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.SCRATCH_REGISTER
        
        
    

    
    
class core_revision_csr_rdl_module_revision_t_0x1a75a3f898b84a83_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Module revision. The core/top module holds the FPGA revision; a    |
    |              |      lower-level module holds the revision of that module.              |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Module revision. The core/top module holds the FPGA revision; a |
    |              |      lower-level module holds the revision of that module.</p>          |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__VERSION_REV', '__VERSION_MINOR', '__VERSION_MAJOR', '__VERSION_ID']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__VERSION_REV:core_revision_csr_rdl_module_revision_t_VERSION_REV_0x61ae1efc155008d_cls = core_revision_csr_rdl_module_revision_t_VERSION_REV_0x61ae1efc155008d_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=8,
                lsb=0, msb=7,
                low=0, high=7),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.VERSION_REV',
            inst_name='VERSION_REV',
            field_type=int)
        self.__VERSION_MINOR:core_revision_csr_rdl_module_revision_t_VERSION_MINOR_0x331e8f7ce1eeb066_cls = core_revision_csr_rdl_module_revision_t_VERSION_MINOR_0x331e8f7ce1eeb066_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=8,
                lsb=8, msb=15,
                low=8, high=15),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.VERSION_MINOR',
            inst_name='VERSION_MINOR',
            field_type=int)
        self.__VERSION_MAJOR:core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x42167e19b6460d02_cls = core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x42167e19b6460d02_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=8,
                lsb=16, msb=23,
                low=16, high=23),
            misc_props=FieldMiscProps(
                default=1,
                is_volatile=False),
            logger_handle=logger_handle+'.VERSION_MAJOR',
            inst_name='VERSION_MAJOR',
            field_type=int)
        self.__VERSION_ID:core_revision_csr_rdl_module_revision_t_VERSION_ID_neg_0x7db5b876ed907819_cls = core_revision_csr_rdl_module_revision_t_VERSION_ID_neg_0x7db5b876ed907819_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=8,
                lsb=24, msb=31,
                low=24, high=31),
            misc_props=FieldMiscProps(
                default=1,
                is_volatile=False),
            logger_handle=logger_handle+'.VERSION_ID',
            inst_name='VERSION_ID',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,VERSION_REV : int,VERSION_MINOR : int,VERSION_MAJOR : int,VERSION_ID : int,) -> int:
        return super().register_value(VERSION_REV=VERSION_REV,VERSION_MINOR=VERSION_MINOR,VERSION_MAJOR=VERSION_MAJOR,VERSION_ID=VERSION_ID,)
    

    

    

    # build the properties for the fields
    
    @property
    def VERSION_REV(self) -> core_revision_csr_rdl_module_revision_t_VERSION_REV_0x61ae1efc155008d_cls:
        """
        Property to access VERSION_REV field of the register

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
        return self.__VERSION_REV
    @property
    def VERSION_MINOR(self) -> core_revision_csr_rdl_module_revision_t_VERSION_MINOR_0x331e8f7ce1eeb066_cls:
        """
        Property to access VERSION_MINOR field of the register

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
        return self.__VERSION_MINOR
    @property
    def VERSION_MAJOR(self) -> core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x42167e19b6460d02_cls:
        """
        Property to access VERSION_MAJOR field of the register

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
        return self.__VERSION_MAJOR
    @property
    def VERSION_ID(self) -> core_revision_csr_rdl_module_revision_t_VERSION_ID_neg_0x7db5b876ed907819_cls:
        """
        Property to access VERSION_ID field of the register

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
        return self.__VERSION_ID

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'VERSION_REV':'VERSION_REV','VERSION_MINOR':'VERSION_MINOR','VERSION_MAJOR':'VERSION_MAJOR','VERSION_ID':'VERSION_ID',
            }

    
    
    
    
    
    
    # nodes:4
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["VERSION_REV"]) -> 'core_revision_csr_rdl_module_revision_t_VERSION_REV_0x61ae1efc155008d_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["VERSION_MINOR"]) -> 'core_revision_csr_rdl_module_revision_t_VERSION_MINOR_0x331e8f7ce1eeb066_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["VERSION_MAJOR"]) -> 'core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x42167e19b6460d02_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["VERSION_ID"]) -> 'core_revision_csr_rdl_module_revision_t_VERSION_ID_neg_0x7db5b876ed907819_cls': ...
                

    @overload
    def get_child_by_system_rdl_name(self, name: str) -> Union['core_revision_csr_rdl_module_revision_t_VERSION_REV_0x61ae1efc155008d_cls', 'core_revision_csr_rdl_module_revision_t_VERSION_MINOR_0x331e8f7ce1eeb066_cls', 'core_revision_csr_rdl_module_revision_t_VERSION_MAJOR_neg_0x42167e19b6460d02_cls', 'core_revision_csr_rdl_module_revision_t_VERSION_ID_neg_0x7db5b876ed907819_cls', ]: ...

    def get_child_by_system_rdl_name(self, name: Any) -> Any:
        return super().get_child_by_system_rdl_name(name)
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Module revision. The core/top module holds the FPGA revision; a lower-level module holds the revision of that module."
    @property
    def rdl_desc(self) -> str:
        return "Module revision. The core/top module holds the FPGA revision; a lower-level module holds the revision of that module."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.VERSION_REV
        yield self.VERSION_MINOR
        yield self.VERSION_MAJOR
        yield self.VERSION_ID
        
        
    

    
    
class core_revision_csr_rdl_irq_enable_t_neg_0x2c6eaee2b8724c6b_cls(RegReadWrite):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Control register - interrupt enable/mask, active high: bit N = 1   |
    |              |      enables interrupt N, bit N = 0 disables (masks) it. All interrupts |
    |              |      are disabled after reset (0x0).                                    |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Control register - interrupt enable/mask, active high: bit N =  |
    |              |      1 enables interrupt N, bit N = 0 disables (masks) it. All          |
    |              |      interrupts are disabled after reset (0x0).</p>                     |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__IRQ_ENABLE']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,MemoryReadWrite]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__IRQ_ENABLE:core_revision_csr_rdl_irq_enable_t_IRQ_ENABLE_0x315025ac2b300485_cls = core_revision_csr_rdl_irq_enable_t_IRQ_ENABLE_0x315025ac2b300485_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.IRQ_ENABLE',
            inst_name='IRQ_ENABLE',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,IRQ_ENABLE : int,) -> int:
        return super().register_value(IRQ_ENABLE=IRQ_ENABLE,)
    

    

    
         
            
    def write_all_fields_without_read( # type: ignore[override]
        self, *,IRQ_ENABLE : int,) -> None:
        return super().write_all_fields_without_read(IRQ_ENABLE=IRQ_ENABLE,)
         
    

    # build the properties for the fields
    
    @property
    def IRQ_ENABLE(self) -> core_revision_csr_rdl_irq_enable_t_IRQ_ENABLE_0x315025ac2b300485_cls:
        """
        Property to access IRQ_ENABLE field of the register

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
        return self.__IRQ_ENABLE

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'IRQ_ENABLE':'IRQ_ENABLE',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_irq_enable_t_IRQ_ENABLE_0x315025ac2b300485_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Control register - interrupt enable/mask, active high: bit N = 1 enables interrupt N, bit N = 0 disables (masks) it. All interrupts are disabled after reset (0x0)."
    @property
    def rdl_desc(self) -> str:
        return "Control register - interrupt enable/mask, active high: bit N = 1 enables interrupt N, bit N = 0 disables (masks) it. All interrupts are disabled after reset (0x0)."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.IRQ_ENABLE
        
        
    

    
    
class core_revision_csr_rdl_irq_pending_t_0x37d7ede07fd0e1f3_cls(RegReadWrite):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Status register - interrupt pending, sticky bits, active high: bit |
    |              |      N = 1 means interrupt N is pending (set on a rising edge of        |
    |              |      interrupt input N), 0 = not pending. Write 1 to clear, writing 0   |
    |              |      has no effect. The module has a single interrupt output signal     |
    |              |      (active high): the OR of all pending bits whose IRQ_ENABLE bit is  |
    |              |      1.                                                                 |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Status register - interrupt pending, sticky bits, active high:  |
    |              |      bit N = 1 means interrupt N is pending (set on a rising edge of    |
    |              |      interrupt input N), 0 = not pending. Write 1 to clear, writing 0   |
    |              |      has no effect. The module has a single interrupt output signal     |
    |              |      (active high): the OR of all pending bits whose IRQ_ENABLE bit is  |
    |              |      1.</p>                                                             |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__IRQ_PENDING']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,MemoryReadWrite]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__IRQ_PENDING:core_revision_csr_rdl_irq_pending_t_IRQ_PENDING_neg_0x68a593d756f63233_cls = core_revision_csr_rdl_irq_pending_t_IRQ_PENDING_neg_0x68a593d756f63233_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=True),
            logger_handle=logger_handle+'.IRQ_PENDING',
            inst_name='IRQ_PENDING',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,IRQ_PENDING : int,) -> int:
        return super().register_value(IRQ_PENDING=IRQ_PENDING,)
    

    

    
         
            
    def write_all_fields_without_read( # type: ignore[override]
        self, *,IRQ_PENDING : int,) -> None:
        return super().write_all_fields_without_read(IRQ_PENDING=IRQ_PENDING,)
         
    

    # build the properties for the fields
    
    @property
    def IRQ_PENDING(self) -> core_revision_csr_rdl_irq_pending_t_IRQ_PENDING_neg_0x68a593d756f63233_cls:
        """
        Property to access IRQ_PENDING field of the register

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
        return self.__IRQ_PENDING

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'IRQ_PENDING':'IRQ_PENDING',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_irq_pending_t_IRQ_PENDING_neg_0x68a593d756f63233_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Status register - interrupt pending, sticky bits, active high: bit N = 1 means interrupt N is pending (set on a rising edge of interrupt input N), 0 = not pending. Write 1 to clear, writing 0 has no effect. The module has a single interrupt output signal (active high): the OR of all pending bits whose IRQ_ENABLE bit is 1."
    @property
    def rdl_desc(self) -> str:
        return "Status register - interrupt pending, sticky bits, active high: bit N = 1 means interrupt N is pending (set on a rising edge of interrupt input N), 0 = not pending. Write 1 to clear, writing 0 has no effect. The module has a single interrupt output signal (active high): the OR of all pending bits whose IRQ_ENABLE bit is 1."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.IRQ_PENDING
        
        
    

    
    
class core_revision_csr_rdl_irq_raw_t_0x3b7143cb8062e6ab_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Status register - raw interrupt values, active high: bit N shows   |
    |              |      the live value of interrupt input N (1 = input high, 0 = input     |
    |              |      low), not sticky.                                                  |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Status register - raw interrupt values, active high: bit N      |
    |              |      shows the live value of interrupt input N (1 = input high, 0 =     |
    |              |      input low), not sticky.</p>                                        |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__IRQ_RAW']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__IRQ_RAW:core_revision_csr_rdl_irq_raw_t_IRQ_RAW_neg_0x2ee336e931930ff5_cls = core_revision_csr_rdl_irq_raw_t_IRQ_RAW_neg_0x2ee336e931930ff5_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=True),
            logger_handle=logger_handle+'.IRQ_RAW',
            inst_name='IRQ_RAW',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,IRQ_RAW : int,) -> int:
        return super().register_value(IRQ_RAW=IRQ_RAW,)
    

    

    

    # build the properties for the fields
    
    @property
    def IRQ_RAW(self) -> core_revision_csr_rdl_irq_raw_t_IRQ_RAW_neg_0x2ee336e931930ff5_cls:
        """
        Property to access IRQ_RAW field of the register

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
        return self.__IRQ_RAW

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'IRQ_RAW':'IRQ_RAW',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_irq_raw_t_IRQ_RAW_neg_0x2ee336e931930ff5_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Status register - raw interrupt values, active high: bit N shows the live value of interrupt input N (1 = input high, 0 = input low), not sticky."
    @property
    def rdl_desc(self) -> str:
        return "Status register - raw interrupt values, active high: bit N shows the live value of interrupt input N (1 = input high, 0 = input low), not sticky."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.IRQ_RAW
        
        
    

    
    
class core_revision_csr_rdl_irq_force_t_neg_0x672d27d03144f38c_cls(RegReadWrite):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Control register - interrupt force, active high: write 1 to bit N  |
    |              |      to emulate interrupt N, write 0 to clear (default 0, nothing       |
    |              |      forced).                                                           |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Control register - interrupt force, active high: write 1 to bit |
    |              |      N to emulate interrupt N, write 0 to clear (default 0, nothing     |
    |              |      forced).</p>                                                       |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__IRQ_FORCE']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,MemoryReadWrite]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__IRQ_FORCE:core_revision_csr_rdl_irq_force_t_IRQ_FORCE_0x7068ce26c288f6a4_cls = core_revision_csr_rdl_irq_force_t_IRQ_FORCE_0x7068ce26c288f6a4_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.IRQ_FORCE',
            inst_name='IRQ_FORCE',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,IRQ_FORCE : int,) -> int:
        return super().register_value(IRQ_FORCE=IRQ_FORCE,)
    

    

    
         
            
    def write_all_fields_without_read( # type: ignore[override]
        self, *,IRQ_FORCE : int,) -> None:
        return super().write_all_fields_without_read(IRQ_FORCE=IRQ_FORCE,)
         
    

    # build the properties for the fields
    
    @property
    def IRQ_FORCE(self) -> core_revision_csr_rdl_irq_force_t_IRQ_FORCE_0x7068ce26c288f6a4_cls:
        """
        Property to access IRQ_FORCE field of the register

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
        return self.__IRQ_FORCE

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'IRQ_FORCE':'IRQ_FORCE',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_irq_force_t_IRQ_FORCE_0x7068ce26c288f6a4_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Control register - interrupt force, active high: write 1 to bit N to emulate interrupt N, write 0 to clear (default 0, nothing forced)."
    @property
    def rdl_desc(self) -> str:
        return "Control register - interrupt force, active high: write 1 to bit N to emulate interrupt N, write 0 to clear (default 0, nothing forced)."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.IRQ_FORCE
        
        
    

    
    
class core_revision_csr_rdl_build_time_t_neg_0x4902847391154a23_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      FPGA build time                                                    |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>FPGA build time</p>                                             |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__BUILD_TIME']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__BUILD_TIME:core_revision_csr_rdl_build_time_t_BUILD_TIME_neg_0x2b94ca7d399b6145_cls = core_revision_csr_rdl_build_time_t_BUILD_TIME_neg_0x2b94ca7d399b6145_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=24,
                lsb=0, msb=23,
                low=0, high=23),
            misc_props=FieldMiscProps(
                default=87848,
                is_volatile=False),
            logger_handle=logger_handle+'.BUILD_TIME',
            inst_name='BUILD_TIME',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,BUILD_TIME : int,) -> int:
        return super().register_value(BUILD_TIME=BUILD_TIME,)
    

    

    

    # build the properties for the fields
    
    @property
    def BUILD_TIME(self) -> core_revision_csr_rdl_build_time_t_BUILD_TIME_neg_0x2b94ca7d399b6145_cls:
        """
        Property to access BUILD_TIME field of the register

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
        return self.__BUILD_TIME

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'BUILD_TIME':'BUILD_TIME',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_build_time_t_BUILD_TIME_neg_0x2b94ca7d399b6145_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "FPGA build time"
    @property
    def rdl_desc(self) -> str:
        return "FPGA build time"
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.BUILD_TIME
        
        
    

    
    
class core_revision_csr_rdl_build_date_t_neg_0x57ab6fc9a3714591_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      FPGA build date                                                    |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>FPGA build date</p>                                             |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__BUILD_DATE']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__BUILD_DATE:core_revision_csr_rdl_build_date_t_BUILD_DATE_neg_0x2c1400367a0b4fa8_cls = core_revision_csr_rdl_build_date_t_BUILD_DATE_neg_0x2c1400367a0b4fa8_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=539365648,
                is_volatile=False),
            logger_handle=logger_handle+'.BUILD_DATE',
            inst_name='BUILD_DATE',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,BUILD_DATE : int,) -> int:
        return super().register_value(BUILD_DATE=BUILD_DATE,)
    

    

    

    # build the properties for the fields
    
    @property
    def BUILD_DATE(self) -> core_revision_csr_rdl_build_date_t_BUILD_DATE_neg_0x2c1400367a0b4fa8_cls:
        """
        Property to access BUILD_DATE field of the register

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
        return self.__BUILD_DATE

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'BUILD_DATE':'BUILD_DATE',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_build_date_t_BUILD_DATE_neg_0x2c1400367a0b4fa8_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "FPGA build date"
    @property
    def rdl_desc(self) -> str:
        return "FPGA build date"
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.BUILD_DATE
        
        
    

    
    
class core_revision_csr_rdl_build_githash_t_neg_0x28ac0f47df18f2ff_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Git commit hash (top 32 bits)                                      |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Git commit hash (top 32 bits)</p>                               |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__BUILD_GITHASH']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__BUILD_GITHASH:core_revision_csr_rdl_build_githash_t_BUILD_GITHASH_neg_0x2472b5efd45c0a77_cls = core_revision_csr_rdl_build_githash_t_BUILD_GITHASH_neg_0x2472b5efd45c0a77_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=1035465713,
                is_volatile=False),
            logger_handle=logger_handle+'.BUILD_GITHASH',
            inst_name='BUILD_GITHASH',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,BUILD_GITHASH : int,) -> int:
        return super().register_value(BUILD_GITHASH=BUILD_GITHASH,)
    

    

    

    # build the properties for the fields
    
    @property
    def BUILD_GITHASH(self) -> core_revision_csr_rdl_build_githash_t_BUILD_GITHASH_neg_0x2472b5efd45c0a77_cls:
        """
        Property to access BUILD_GITHASH field of the register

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
        return self.__BUILD_GITHASH

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'BUILD_GITHASH':'BUILD_GITHASH',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_build_githash_t_BUILD_GITHASH_neg_0x2472b5efd45c0a77_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Git commit hash (top 32 bits)"
    @property
    def rdl_desc(self) -> str:
        return "Git commit hash (top 32 bits)"
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.BUILD_GITHASH
        
        
    

    
    
class core_revision_csr_rdl_jenkins_build_number_t_0x3c31b96e019ae625_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      Build number from Jenkins automation environment. 0 indicates      |
    |              |      manual build.                                                      |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>Build number from Jenkins automation environment. 0 indicates   |
    |              |      manual build.</p>                                                  |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__JENKINS_BUILD_NUMBER']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__JENKINS_BUILD_NUMBER:core_revision_csr_rdl_jenkins_build_number_t_JENKINS_BUILD_NUMBER_neg_0x9ad90c9964b73bd_cls = core_revision_csr_rdl_jenkins_build_number_t_JENKINS_BUILD_NUMBER_neg_0x9ad90c9964b73bd_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.JENKINS_BUILD_NUMBER',
            inst_name='JENKINS_BUILD_NUMBER',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,JENKINS_BUILD_NUMBER : int,) -> int:
        return super().register_value(JENKINS_BUILD_NUMBER=JENKINS_BUILD_NUMBER,)
    

    

    

    # build the properties for the fields
    
    @property
    def JENKINS_BUILD_NUMBER(self) -> core_revision_csr_rdl_jenkins_build_number_t_JENKINS_BUILD_NUMBER_neg_0x9ad90c9964b73bd_cls:
        """
        Property to access JENKINS_BUILD_NUMBER field of the register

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
        return self.__JENKINS_BUILD_NUMBER

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'JENKINS_BUILD_NUMBER':'JENKINS_BUILD_NUMBER',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_jenkins_build_number_t_JENKINS_BUILD_NUMBER_neg_0x9ad90c9964b73bd_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "Build number from Jenkins automation environment. 0 indicates manual build."
    @property
    def rdl_desc(self) -> str:
        return "Build number from Jenkins automation environment. 0 indicates manual build."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.JENKINS_BUILD_NUMBER
        
        
    

    
    
class core_revision_csr_rdl_fpga_uptime_t_neg_0x2a486ffa0a5679a5_cls(RegReadOnly):
    """
    Class to represent a register in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      FPGA up-time in seconds, incrementing.                             |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>FPGA up-time in seconds, incrementing.</p>                      |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__FPGA_UPTIME']

    def __init__(self,
                 address: int,
                 logger_handle: str,
                 inst_name: str,
                 parent: Union[AddressMap,RegFile,ReadableMemory]):

        super().__init__(address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        # build the field attributes
        
        self.__FPGA_UPTIME:core_revision_csr_rdl_fpga_uptime_t_FPGA_UPTIME_neg_0x75482520c4c278e4_cls = core_revision_csr_rdl_fpga_uptime_t_FPGA_UPTIME_neg_0x75482520c4c278e4_cls(
            parent_register=self,
            size_props=FieldSizeProps(
                width=32,
                lsb=0, msb=31,
                low=0, high=31),
            misc_props=FieldMiscProps(
                default=0,
                is_volatile=False),
            logger_handle=logger_handle+'.FPGA_UPTIME',
            inst_name='FPGA_UPTIME',
            field_type=int)

    @property
    def width(self) -> int:
        return 32

    @property
    def accesswidth(self) -> int:
        return 32

    
    
    def register_value( # type: ignore[override]
        self, *,FPGA_UPTIME : int,) -> int:
        return super().register_value(FPGA_UPTIME=FPGA_UPTIME,)
    

    

    

    # build the properties for the fields
    
    @property
    def FPGA_UPTIME(self) -> core_revision_csr_rdl_fpga_uptime_t_FPGA_UPTIME_neg_0x75482520c4c278e4_cls:
        """
        Property to access FPGA_UPTIME field of the register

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
        return self.__FPGA_UPTIME

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'FPGA_UPTIME':'FPGA_UPTIME',
            }

    
    
    
    
    
    
                
    def get_child_by_system_rdl_name(self, name: Any) -> 'core_revision_csr_rdl_fpga_uptime_t_FPGA_UPTIME_neg_0x75482520c4c278e4_cls':
        return super().get_child_by_system_rdl_name(name)
                
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "FPGA up-time in seconds, incrementing."
    @property
    def rdl_desc(self) -> str:
        return "FPGA up-time in seconds, incrementing."
    
    

    
    def __iter__(self) -> Iterator[Union[FieldReadOnly,FieldWriteOnly,FieldReadWrite]]:
        
        
        yield self.FPGA_UPTIME
        
        
    


if __name__ == '__main__':
    pass