


"""
Python Wrapper for the core_revision_csr_rdl register model

This code was generated from the PeakRDL-python package version 4.0.0

"""












from typing import Iterator
from typing import Optional
from typing import Union
from typing import Type
from typing import overload
from typing import Literal
from typing import Any
from typing import NoReturn
import warnings

from ..lib import Node, NodeArray, Base
from ..lib import UDPStruct

from ..lib  import AddressMapArray, RegFileArray
from ..lib import Memory, MemoryArray
from ..lib import AddressMap
from ..lib import RegFile
from ..lib  import AddressMapArray
from ..lib  import RegFileArray
from ..lib import MemoryReadOnly, MemoryWriteOnly, MemoryReadWrite
from ..lib import MemoryReadOnlyArray, MemoryWriteOnlyArray, MemoryReadWriteArray
from ..lib import Reg, RegArray
from ..lib import RegReadOnly, RegWriteOnly, RegReadWrite
from ..lib import RegReadOnlyArray, RegWriteOnlyArray, RegReadWriteArray
from ..lib import FieldReadOnly, FieldWriteOnly, FieldReadWrite, Field

from ..lib import ReadableRegister, WritableRegister
from ..lib import ReadableMemory, WritableMemory
from ..lib import ReadableRegisterArray, WriteableRegisterArray



from ..lib import NormalCallbackSet





from ._registers import core_revision_csr_rdl_module_name_0_t_0x6da50e36c4583f03_cls
from ._registers import core_revision_csr_rdl_module_name_1_t_0x637f267aaf36b145_cls
from ._registers import core_revision_csr_rdl_module_name_2_t_neg_0x321f1823d6bd35b_cls
from ._registers import core_revision_csr_rdl_module_name_3_t_0x759bfa76fefea3f9_cls
from ._registers import core_revision_csr_rdl_scratch_register_t_0x591d0598d4015c66_cls
from ._registers import core_revision_csr_rdl_module_revision_t_0x1a75a3f898b84a83_cls
from ._registers import core_revision_csr_rdl_irq_enable_t_neg_0x2c6eaee2b8724c6b_cls
from ._registers import core_revision_csr_rdl_irq_pending_t_0x37d7ede07fd0e1f3_cls
from ._registers import core_revision_csr_rdl_irq_raw_t_0x3b7143cb8062e6ab_cls
from ._registers import core_revision_csr_rdl_irq_force_t_neg_0x672d27d03144f38c_cls
from ._registers import core_revision_csr_rdl_build_time_t_neg_0x4902847391154a23_cls
from ._registers import core_revision_csr_rdl_build_date_t_neg_0x57ab6fc9a3714591_cls
from ._registers import core_revision_csr_rdl_build_githash_t_neg_0x28ac0f47df18f2ff_cls
from ._registers import core_revision_csr_rdl_jenkins_build_number_t_0x3c31b96e019ae625_cls
from ._registers import core_revision_csr_rdl_fpga_uptime_t_neg_0x2a486ffa0a5679a5_cls


# addrmap, regfile, memor and register definitions
    
    
class core_revision_csr_rdl_neg_0x30c1ce1a5d6a98b2_cls(AddressMap):
    """
    Class to represent a address map in the register model

    +--------------+-------------------------------------------------------------------------+
    | SystemRDL    | Value                                                                   |
    | Field        |                                                                         |
    +==============+=========================================================================+
    | Name         | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      64 KB: AXI4 Lite registers with the revision and build information |
    |              |      of the FPGA.                                                       |
    +--------------+-------------------------------------------------------------------------+
    | Description  | .. raw:: html                                                           |
    |              |                                                                         |
    |              |      <p>64 KB: AXI4 Lite registers with the revision and build          |
    |              |      information of the FPGA.</p>                                       |
    +--------------+-------------------------------------------------------------------------+
    """

    __slots__ : list[str] = ['__MODULE_NAME_0', '__MODULE_NAME_1', '__MODULE_NAME_2', '__MODULE_NAME_3', '__SCRATCH_REGISTER', '__MODULE_REVISION', '__IRQ_ENABLE', '__IRQ_PENDING', '__IRQ_RAW', '__IRQ_FORCE', '__BUILD_TIME', '__BUILD_DATE', '__BUILD_GITHASH', '__JENKINS_BUILD_NUMBER', '__FPGA_UPTIME']

    def __init__(self, *,
                 address:int=0,
                 logger_handle:str='reg_model.core_revision_csr_rdl',
                 inst_name:str='core_revision_csr_rdl',
                 callbacks: Optional[NormalCallbackSet]=None,
                 parent:Optional[AddressMap]=None):

        if callbacks is not None:
            if not isinstance(callbacks, NormalCallbackSet):
                raise TypeError(f'callbacks should be NormalCallbackSet got {type(callbacks)}')

        super().__init__(callbacks=callbacks,
                         address=address,
                         logger_handle=logger_handle,
                         inst_name=inst_name,
                         parent=parent)

        
            
        self.__MODULE_NAME_0:core_revision_csr_rdl_module_name_0_t_0x6da50e36c4583f03_cls = core_revision_csr_rdl_module_name_0_t_0x6da50e36c4583f03_cls(
                                                                     address=self.address+0,
                                                                     logger_handle=logger_handle+'.MODULE_NAME_0',
                                                                     inst_name='MODULE_NAME_0', parent=self)
        
            
        self.__MODULE_NAME_1:core_revision_csr_rdl_module_name_1_t_0x637f267aaf36b145_cls = core_revision_csr_rdl_module_name_1_t_0x637f267aaf36b145_cls(
                                                                     address=self.address+4,
                                                                     logger_handle=logger_handle+'.MODULE_NAME_1',
                                                                     inst_name='MODULE_NAME_1', parent=self)
        
            
        self.__MODULE_NAME_2:core_revision_csr_rdl_module_name_2_t_neg_0x321f1823d6bd35b_cls = core_revision_csr_rdl_module_name_2_t_neg_0x321f1823d6bd35b_cls(
                                                                     address=self.address+8,
                                                                     logger_handle=logger_handle+'.MODULE_NAME_2',
                                                                     inst_name='MODULE_NAME_2', parent=self)
        
            
        self.__MODULE_NAME_3:core_revision_csr_rdl_module_name_3_t_0x759bfa76fefea3f9_cls = core_revision_csr_rdl_module_name_3_t_0x759bfa76fefea3f9_cls(
                                                                     address=self.address+12,
                                                                     logger_handle=logger_handle+'.MODULE_NAME_3',
                                                                     inst_name='MODULE_NAME_3', parent=self)
        
            
        self.__SCRATCH_REGISTER:core_revision_csr_rdl_scratch_register_t_0x591d0598d4015c66_cls = core_revision_csr_rdl_scratch_register_t_0x591d0598d4015c66_cls(
                                                                     address=self.address+16,
                                                                     logger_handle=logger_handle+'.SCRATCH_REGISTER',
                                                                     inst_name='SCRATCH_REGISTER', parent=self)
        
            
        self.__MODULE_REVISION:core_revision_csr_rdl_module_revision_t_0x1a75a3f898b84a83_cls = core_revision_csr_rdl_module_revision_t_0x1a75a3f898b84a83_cls(
                                                                     address=self.address+20,
                                                                     logger_handle=logger_handle+'.MODULE_REVISION',
                                                                     inst_name='MODULE_REVISION', parent=self)
        
            
        self.__IRQ_ENABLE:core_revision_csr_rdl_irq_enable_t_neg_0x2c6eaee2b8724c6b_cls = core_revision_csr_rdl_irq_enable_t_neg_0x2c6eaee2b8724c6b_cls(
                                                                     address=self.address+24,
                                                                     logger_handle=logger_handle+'.IRQ_ENABLE',
                                                                     inst_name='IRQ_ENABLE', parent=self)
        
            
        self.__IRQ_PENDING:core_revision_csr_rdl_irq_pending_t_0x37d7ede07fd0e1f3_cls = core_revision_csr_rdl_irq_pending_t_0x37d7ede07fd0e1f3_cls(
                                                                     address=self.address+28,
                                                                     logger_handle=logger_handle+'.IRQ_PENDING',
                                                                     inst_name='IRQ_PENDING', parent=self)
        
            
        self.__IRQ_RAW:core_revision_csr_rdl_irq_raw_t_0x3b7143cb8062e6ab_cls = core_revision_csr_rdl_irq_raw_t_0x3b7143cb8062e6ab_cls(
                                                                     address=self.address+32,
                                                                     logger_handle=logger_handle+'.IRQ_RAW',
                                                                     inst_name='IRQ_RAW', parent=self)
        
            
        self.__IRQ_FORCE:core_revision_csr_rdl_irq_force_t_neg_0x672d27d03144f38c_cls = core_revision_csr_rdl_irq_force_t_neg_0x672d27d03144f38c_cls(
                                                                     address=self.address+36,
                                                                     logger_handle=logger_handle+'.IRQ_FORCE',
                                                                     inst_name='IRQ_FORCE', parent=self)
        
            
        self.__BUILD_TIME:core_revision_csr_rdl_build_time_t_neg_0x4902847391154a23_cls = core_revision_csr_rdl_build_time_t_neg_0x4902847391154a23_cls(
                                                                     address=self.address+40,
                                                                     logger_handle=logger_handle+'.BUILD_TIME',
                                                                     inst_name='BUILD_TIME', parent=self)
        
            
        self.__BUILD_DATE:core_revision_csr_rdl_build_date_t_neg_0x57ab6fc9a3714591_cls = core_revision_csr_rdl_build_date_t_neg_0x57ab6fc9a3714591_cls(
                                                                     address=self.address+44,
                                                                     logger_handle=logger_handle+'.BUILD_DATE',
                                                                     inst_name='BUILD_DATE', parent=self)
        
            
        self.__BUILD_GITHASH:core_revision_csr_rdl_build_githash_t_neg_0x28ac0f47df18f2ff_cls = core_revision_csr_rdl_build_githash_t_neg_0x28ac0f47df18f2ff_cls(
                                                                     address=self.address+48,
                                                                     logger_handle=logger_handle+'.BUILD_GITHASH',
                                                                     inst_name='BUILD_GITHASH', parent=self)
        
            
        self.__JENKINS_BUILD_NUMBER:core_revision_csr_rdl_jenkins_build_number_t_0x3c31b96e019ae625_cls = core_revision_csr_rdl_jenkins_build_number_t_0x3c31b96e019ae625_cls(
                                                                     address=self.address+52,
                                                                     logger_handle=logger_handle+'.JENKINS_BUILD_NUMBER',
                                                                     inst_name='JENKINS_BUILD_NUMBER', parent=self)
        
            
        self.__FPGA_UPTIME:core_revision_csr_rdl_fpga_uptime_t_neg_0x2a486ffa0a5679a5_cls = core_revision_csr_rdl_fpga_uptime_t_neg_0x2a486ffa0a5679a5_cls(
                                                                     address=self.address+56,
                                                                     logger_handle=logger_handle+'.FPGA_UPTIME',
                                                                     inst_name='FPGA_UPTIME', parent=self)
        

    @property
    def size(self) -> int:
        return 60
    @property
    def MODULE_NAME_0(self) -> 'core_revision_csr_rdl_module_name_0_t_0x6da50e36c4583f03_cls':
        """
        Property to access MODULE_NAME_0 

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
        return self.__MODULE_NAME_0
        
    @property
    def MODULE_NAME_1(self) -> 'core_revision_csr_rdl_module_name_1_t_0x637f267aaf36b145_cls':
        """
        Property to access MODULE_NAME_1 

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
        return self.__MODULE_NAME_1
        
    @property
    def MODULE_NAME_2(self) -> 'core_revision_csr_rdl_module_name_2_t_neg_0x321f1823d6bd35b_cls':
        """
        Property to access MODULE_NAME_2 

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
        return self.__MODULE_NAME_2
        
    @property
    def MODULE_NAME_3(self) -> 'core_revision_csr_rdl_module_name_3_t_0x759bfa76fefea3f9_cls':
        """
        Property to access MODULE_NAME_3 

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
        return self.__MODULE_NAME_3
        
    @property
    def SCRATCH_REGISTER(self) -> 'core_revision_csr_rdl_scratch_register_t_0x591d0598d4015c66_cls':
        """
        Property to access SCRATCH_REGISTER 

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
        return self.__SCRATCH_REGISTER
        
    @property
    def MODULE_REVISION(self) -> 'core_revision_csr_rdl_module_revision_t_0x1a75a3f898b84a83_cls':
        """
        Property to access MODULE_REVISION 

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
        return self.__MODULE_REVISION
        
    @property
    def IRQ_ENABLE(self) -> 'core_revision_csr_rdl_irq_enable_t_neg_0x2c6eaee2b8724c6b_cls':
        """
        Property to access IRQ_ENABLE 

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
        return self.__IRQ_ENABLE
        
    @property
    def IRQ_PENDING(self) -> 'core_revision_csr_rdl_irq_pending_t_0x37d7ede07fd0e1f3_cls':
        """
        Property to access IRQ_PENDING 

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
        return self.__IRQ_PENDING
        
    @property
    def IRQ_RAW(self) -> 'core_revision_csr_rdl_irq_raw_t_0x3b7143cb8062e6ab_cls':
        """
        Property to access IRQ_RAW 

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
        return self.__IRQ_RAW
        
    @property
    def IRQ_FORCE(self) -> 'core_revision_csr_rdl_irq_force_t_neg_0x672d27d03144f38c_cls':
        """
        Property to access IRQ_FORCE 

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
        return self.__IRQ_FORCE
        
    @property
    def BUILD_TIME(self) -> 'core_revision_csr_rdl_build_time_t_neg_0x4902847391154a23_cls':
        """
        Property to access BUILD_TIME 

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
        return self.__BUILD_TIME
        
    @property
    def BUILD_DATE(self) -> 'core_revision_csr_rdl_build_date_t_neg_0x57ab6fc9a3714591_cls':
        """
        Property to access BUILD_DATE 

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
        return self.__BUILD_DATE
        
    @property
    def BUILD_GITHASH(self) -> 'core_revision_csr_rdl_build_githash_t_neg_0x28ac0f47df18f2ff_cls':
        """
        Property to access BUILD_GITHASH 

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
        return self.__BUILD_GITHASH
        
    @property
    def JENKINS_BUILD_NUMBER(self) -> 'core_revision_csr_rdl_jenkins_build_number_t_0x3c31b96e019ae625_cls':
        """
        Property to access JENKINS_BUILD_NUMBER 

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
        return self.__JENKINS_BUILD_NUMBER
        
    @property
    def FPGA_UPTIME(self) -> 'core_revision_csr_rdl_fpga_uptime_t_neg_0x2a486ffa0a5679a5_cls':
        """
        Property to access FPGA_UPTIME 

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
        return self.__FPGA_UPTIME
        

    
    @property
    def systemrdl_python_child_name_map(self) -> dict[str, str]:
        return {'MODULE_NAME_0':'MODULE_NAME_0','MODULE_NAME_1':'MODULE_NAME_1','MODULE_NAME_2':'MODULE_NAME_2','MODULE_NAME_3':'MODULE_NAME_3','SCRATCH_REGISTER':'SCRATCH_REGISTER','MODULE_REVISION':'MODULE_REVISION','IRQ_ENABLE':'IRQ_ENABLE','IRQ_PENDING':'IRQ_PENDING','IRQ_RAW':'IRQ_RAW','IRQ_FORCE':'IRQ_FORCE','BUILD_TIME':'BUILD_TIME','BUILD_DATE':'BUILD_DATE','BUILD_GITHASH':'BUILD_GITHASH','JENKINS_BUILD_NUMBER':'JENKINS_BUILD_NUMBER','FPGA_UPTIME':'FPGA_UPTIME',
            }

    
    
    
    
    
    
    # nodes:15
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["MODULE_NAME_0"]) -> 'core_revision_csr_rdl_module_name_0_t_0x6da50e36c4583f03_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["MODULE_NAME_1"]) -> 'core_revision_csr_rdl_module_name_1_t_0x637f267aaf36b145_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["MODULE_NAME_2"]) -> 'core_revision_csr_rdl_module_name_2_t_neg_0x321f1823d6bd35b_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["MODULE_NAME_3"]) -> 'core_revision_csr_rdl_module_name_3_t_0x759bfa76fefea3f9_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["SCRATCH_REGISTER"]) -> 'core_revision_csr_rdl_scratch_register_t_0x591d0598d4015c66_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["MODULE_REVISION"]) -> 'core_revision_csr_rdl_module_revision_t_0x1a75a3f898b84a83_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["IRQ_ENABLE"]) -> 'core_revision_csr_rdl_irq_enable_t_neg_0x2c6eaee2b8724c6b_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["IRQ_PENDING"]) -> 'core_revision_csr_rdl_irq_pending_t_0x37d7ede07fd0e1f3_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["IRQ_RAW"]) -> 'core_revision_csr_rdl_irq_raw_t_0x3b7143cb8062e6ab_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["IRQ_FORCE"]) -> 'core_revision_csr_rdl_irq_force_t_neg_0x672d27d03144f38c_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["BUILD_TIME"]) -> 'core_revision_csr_rdl_build_time_t_neg_0x4902847391154a23_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["BUILD_DATE"]) -> 'core_revision_csr_rdl_build_date_t_neg_0x57ab6fc9a3714591_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["BUILD_GITHASH"]) -> 'core_revision_csr_rdl_build_githash_t_neg_0x28ac0f47df18f2ff_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["JENKINS_BUILD_NUMBER"]) -> 'core_revision_csr_rdl_jenkins_build_number_t_0x3c31b96e019ae625_cls': ...
                
                
    @overload
    def get_child_by_system_rdl_name(self, name: Literal["FPGA_UPTIME"]) -> 'core_revision_csr_rdl_fpga_uptime_t_neg_0x2a486ffa0a5679a5_cls': ...
                

    @overload
    def get_child_by_system_rdl_name(self, name: str) -> Union['core_revision_csr_rdl_module_name_0_t_0x6da50e36c4583f03_cls', 'core_revision_csr_rdl_module_name_1_t_0x637f267aaf36b145_cls', 'core_revision_csr_rdl_module_name_2_t_neg_0x321f1823d6bd35b_cls', 'core_revision_csr_rdl_module_name_3_t_0x759bfa76fefea3f9_cls', 'core_revision_csr_rdl_scratch_register_t_0x591d0598d4015c66_cls', 'core_revision_csr_rdl_module_revision_t_0x1a75a3f898b84a83_cls', 'core_revision_csr_rdl_irq_enable_t_neg_0x2c6eaee2b8724c6b_cls', 'core_revision_csr_rdl_irq_pending_t_0x37d7ede07fd0e1f3_cls', 'core_revision_csr_rdl_irq_raw_t_0x3b7143cb8062e6ab_cls', 'core_revision_csr_rdl_irq_force_t_neg_0x672d27d03144f38c_cls', 'core_revision_csr_rdl_build_time_t_neg_0x4902847391154a23_cls', 'core_revision_csr_rdl_build_date_t_neg_0x57ab6fc9a3714591_cls', 'core_revision_csr_rdl_build_githash_t_neg_0x28ac0f47df18f2ff_cls', 'core_revision_csr_rdl_jenkins_build_number_t_0x3c31b96e019ae625_cls', 'core_revision_csr_rdl_fpga_uptime_t_neg_0x2a486ffa0a5679a5_cls', ]: ...

    def get_child_by_system_rdl_name(self, name: Any) -> Any:
        return super().get_child_by_system_rdl_name(name)
    


    

    
    

    @property
    def rdl_name(self) -> str:
        return "64 KB: AXI4 Lite registers with the revision and build information of the FPGA."
    @property
    def rdl_desc(self) -> str:
        return "64 KB: AXI4 Lite registers with the revision and build information of the FPGA."
    
    

    
    def __iter__(self) -> Iterator[Union[Node, NodeArray]]:
        
        
        yield self.MODULE_NAME_0
        yield self.MODULE_NAME_1
        yield self.MODULE_NAME_2
        yield self.MODULE_NAME_3
        yield self.SCRATCH_REGISTER
        yield self.MODULE_REVISION
        yield self.IRQ_ENABLE
        yield self.IRQ_PENDING
        yield self.IRQ_RAW
        yield self.IRQ_FORCE
        yield self.BUILD_TIME
        yield self.BUILD_DATE
        yield self.BUILD_GITHASH
        yield self.JENKINS_BUILD_NUMBER
        yield self.FPGA_UPTIME
        
        
    


core_revision_csr_rdl_cls = core_revision_csr_rdl_neg_0x30c1ce1a5d6a98b2_cls

if __name__ == '__main__':
    # dummy functions to demonstrate the class
    def read_addr_space(addr: int, width: int, accesswidth: int) -> int:
        """
        Callback to simulate the operation of the package, everytime the read is called, it will
        request the user input the value to be read back.

        Args:
            addr: Address to write to
            width: Width of the register in bits
            accesswidth: Minimum access width of the register in bits

        Returns:
            value inputted by the used
        """
        assert isinstance(addr, int)
        assert isinstance(width, int)
        assert isinstance(accesswidth, int)
        return int(input('value to read from address:0x%X'%addr))

    def write_addr_space(addr: int, width: int, accesswidth: int, data: int) -> None:
        """
        Callback to simulate the operation of the package, everytime the read is called, it will
        request the user input the value to be read back.

        Args:
            addr: Address to write to
            width: Width of the register in bits
            accesswidth: Minimum access width of the register in bits
            data: value to be written to the register

        Returns:
            None
        """
        assert isinstance(addr, int)
        assert isinstance(width, int)
        assert isinstance(accesswidth, int)
        assert isinstance(data, int)
        print('write data:0x%X to address:0x%X'%(data, addr))

    # create an instance of the class
    core_revision_csr_rdl = core_revision_csr_rdl_cls(callbacks = NormalCallbackSet(read_callback=read_addr_space,
                                                                                                     write_callback=write_addr_space))