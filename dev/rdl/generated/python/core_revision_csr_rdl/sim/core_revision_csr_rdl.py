


"""
Python Wrapper for the core_revision_csr_rdl register model

This code was generated from the PeakRDL-python package version 4.0.0

"""





from typing import Union

from ..sim_lib.register import Register, MemoryRegister
from ..sim_lib.memory import Memory
from ..sim_lib.simulator import MemoryEntry
from ..sim_lib.field import FieldDefinition, FieldType

from ..sim_lib.simulator import Simulator

class core_revision_csr_rdl_simulator_cls(Simulator):

    def _build_registers(self) -> dict[int, Union[list[Union[MemoryRegister, Register]], Union[MemoryRegister, Register]]]:
        return {
            0 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.MODULE_NAME_0', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='MODULE_NAME', field_type=FieldType.READONLY),
                                                ]),
            4 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.MODULE_NAME_1', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='MODULE_NAME', field_type=FieldType.READONLY),
                                                ]),
            8 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.MODULE_NAME_2', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='MODULE_NAME', field_type=FieldType.READONLY),
                                                ]),
            12 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.MODULE_NAME_3', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='MODULE_NAME', field_type=FieldType.READONLY),
                                                ]),
            16 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.SCRATCH_REGISTER', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='SCRATCH_REGISTER', field_type=FieldType.READWRITE),
                                                ]),
            20 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.MODULE_REVISION', readable=True, writable=False,
                                         fields=[FieldDefinition(high=7, low=0, msb=7, lsb=0, inst_name='VERSION_REV', field_type=FieldType.READONLY),FieldDefinition(high=15, low=8, msb=15, lsb=8, inst_name='VERSION_MINOR', field_type=FieldType.READONLY),FieldDefinition(high=23, low=16, msb=23, lsb=16, inst_name='VERSION_MAJOR', field_type=FieldType.READONLY),FieldDefinition(high=31, low=24, msb=31, lsb=24, inst_name='VERSION_ID', field_type=FieldType.READONLY),
                                                ]),
            24 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.IRQ_ENABLE', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='IRQ_ENABLE', field_type=FieldType.READWRITE),
                                                ]),
            28 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.IRQ_PENDING', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='IRQ_PENDING', field_type=FieldType.READWRITE),
                                                ]),
            32 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.IRQ_RAW', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='IRQ_RAW', field_type=FieldType.READONLY),
                                                ]),
            36 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.IRQ_FORCE', readable=True, writable=True,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='IRQ_FORCE', field_type=FieldType.READWRITE),
                                                ]),
            40 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.BUILD_TIME', readable=True, writable=False,
                                         fields=[FieldDefinition(high=23, low=0, msb=23, lsb=0, inst_name='BUILD_TIME', field_type=FieldType.READONLY),
                                                ]),
            44 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.BUILD_DATE', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='BUILD_DATE', field_type=FieldType.READONLY),
                                                ]),
            48 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.BUILD_GITHASH', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='BUILD_GITHASH', field_type=FieldType.READONLY),
                                                ]),
            52 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.JENKINS_BUILD_NUMBER', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='JENKINS_BUILD_NUMBER', field_type=FieldType.READONLY),
                                                ]),
            56 : 
    Register(width=32, full_inst_name='core_revision_csr_rdl.FPGA_UPTIME', readable=True, writable=False,
                                         fields=[FieldDefinition(high=31, low=0, msb=31, lsb=0, inst_name='FPGA_UPTIME', field_type=FieldType.READONLY),
                                                ]),
        }

    def _build_memories(self) -> list[MemoryEntry]:
        return [
        ]

if __name__ == '__main__':
    pass
