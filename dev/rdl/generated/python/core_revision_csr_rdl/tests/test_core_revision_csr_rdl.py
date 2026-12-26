


"""
Unit Tests for the core_revision_csr_rdl register model Python Wrapper

This code was generated from the PeakRDL-python package version 4.0.0
"""






from typing import Union,Iterable

import unittest
from unittest.mock import patch, call

import random
from itertools import combinations, chain
import math
from enum import IntEnum


from ..lib import UnsupportedWidthError

from ..reg_model import RegModel
from ..reg_model.core_revision_csr_rdl_property_enums import *


from ..lib import FieldReadOnly, FieldWriteOnly, FieldReadWrite
from ..lib import RegReadWrite, RegReadOnly, RegWriteOnly
from ..lib import RegReadWriteArray, RegReadOnlyArray, RegWriteOnlyArray
from ..lib import MemoryReadOnly, MemoryWriteOnly, MemoryReadWrite
from ..lib import MemoryReadOnlyArray, MemoryWriteOnlyArray, MemoryReadWriteArray
from ..lib import AddressMap, RegFile
from ..lib import AddressMapArray, RegFileArray
from ..lib import Memory


from ..lib import NodeArray
from ..lib import Field
from ..lib import Reg
from ..lib import SystemRDLEnum, SystemRDLEnumEntry

from ..lib_test import reverse_bits
from ..lib_test import NodeIterators

from ._core_revision_csr_rdl_test_base import core_revision_csr_rdl_TestCase, core_revision_csr_rdl_TestCase_BlockAccess
from ._core_revision_csr_rdl_test_base import __name__ as base_name
from ._core_revision_csr_rdl_test_base import random_enum_reg_value




class core_revision_csr_rdl_single_access(core_revision_csr_rdl_TestCase): # type: ignore[valid-type,misc]



    def test_user_defined_properties(self)  -> None:
        """
        Walk the address map and check user defined properties are correctly pulled up
        """
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_0'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_0.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_1'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_1.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_2'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_2.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_3'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_3.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.SCRATCH_REGISTER'):
            
            
            self.assertDictEqual(self.dut.SCRATCH_REGISTER.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_REVISION'):
            
            
            self.assertDictEqual(self.dut.MODULE_REVISION.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_ENABLE'):
            
            
            self.assertDictEqual(self.dut.IRQ_ENABLE.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_PENDING'):
            
            
            self.assertDictEqual(self.dut.IRQ_PENDING.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_RAW'):
            
            
            self.assertDictEqual(self.dut.IRQ_RAW.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_FORCE'):
            
            
            self.assertDictEqual(self.dut.IRQ_FORCE.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_TIME'):
            
            
            self.assertDictEqual(self.dut.BUILD_TIME.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_DATE'):
            
            
            self.assertDictEqual(self.dut.BUILD_DATE.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_GITHASH'):
            
            
            self.assertDictEqual(self.dut.BUILD_GITHASH.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.JENKINS_BUILD_NUMBER'):
            
            
            self.assertDictEqual(self.dut.JENKINS_BUILD_NUMBER.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.FPGA_UPTIME'):
            
            
            self.assertDictEqual(self.dut.FPGA_UPTIME.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_0.MODULE_NAME'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_0.MODULE_NAME.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_1.MODULE_NAME'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_1.MODULE_NAME.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_2.MODULE_NAME'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_2.MODULE_NAME.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_3.MODULE_NAME'):
            
            
            self.assertDictEqual(self.dut.MODULE_NAME_3.MODULE_NAME.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.SCRATCH_REGISTER.SCRATCH_REGISTER'):
            
            
            self.assertDictEqual(self.dut.SCRATCH_REGISTER.SCRATCH_REGISTER.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_REVISION.VERSION_REV'):
            
            
            self.assertDictEqual(self.dut.MODULE_REVISION.VERSION_REV.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_REVISION.VERSION_MINOR'):
            
            
            self.assertDictEqual(self.dut.MODULE_REVISION.VERSION_MINOR.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_REVISION.VERSION_MAJOR'):
            
            
            self.assertDictEqual(self.dut.MODULE_REVISION.VERSION_MAJOR.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_REVISION.VERSION_ID'):
            
            
            self.assertDictEqual(self.dut.MODULE_REVISION.VERSION_ID.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_ENABLE.IRQ_ENABLE'):
            
            
            self.assertDictEqual(self.dut.IRQ_ENABLE.IRQ_ENABLE.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_PENDING.IRQ_PENDING'):
            
            
            self.assertDictEqual(self.dut.IRQ_PENDING.IRQ_PENDING.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_RAW.IRQ_RAW'):
            
            
            self.assertDictEqual(self.dut.IRQ_RAW.IRQ_RAW.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_FORCE.IRQ_FORCE'):
            
            
            self.assertDictEqual(self.dut.IRQ_FORCE.IRQ_FORCE.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_TIME.BUILD_TIME'):
            
            
            self.assertDictEqual(self.dut.BUILD_TIME.BUILD_TIME.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_DATE.BUILD_DATE'):
            
            
            self.assertDictEqual(self.dut.BUILD_DATE.BUILD_DATE.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_GITHASH.BUILD_GITHASH'):
            
            
            self.assertDictEqual(self.dut.BUILD_GITHASH.BUILD_GITHASH.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.JENKINS_BUILD_NUMBER.JENKINS_BUILD_NUMBER'):
            
            
            self.assertDictEqual(self.dut.JENKINS_BUILD_NUMBER.JENKINS_BUILD_NUMBER.udp,{})
            
        with self.subTest(msg='register: core_revision_csr_rdl.FPGA_UPTIME.FPGA_UPTIME'):
            
            
            self.assertDictEqual(self.dut.FPGA_UPTIME.FPGA_UPTIME.udp,{})
            
        

     

    def test_register(self) -> None:
        """
        Walk the registers in the register map and check:
        - the properties
        - it can be read and written to correctly
        """
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_0'):
            self._single_register_property_test(rut=self.dut.MODULE_NAME_0, address=0, width=32, accesswidth=32, size=4,
                                                rdl_name="ASCII module name, characters 13-16 (last character in bits [7:0]).",
                                                rdl_desc="ASCII module name, characters 13-16 (last character in bits [7:0]).",
                                                inst_name='MODULE_NAME_0',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.MODULE_NAME_0, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['MODULE_NAME', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_1'):
            self._single_register_property_test(rut=self.dut.MODULE_NAME_1, address=4, width=32, accesswidth=32, size=4,
                                                rdl_name="ASCII module name, characters 9-12.",
                                                rdl_desc="ASCII module name, characters 9-12.",
                                                inst_name='MODULE_NAME_1',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.MODULE_NAME_1, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['MODULE_NAME', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_2'):
            self._single_register_property_test(rut=self.dut.MODULE_NAME_2, address=8, width=32, accesswidth=32, size=4,
                                                rdl_name="ASCII module name, characters 5-8.",
                                                rdl_desc="ASCII module name, characters 5-8.",
                                                inst_name='MODULE_NAME_2',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.MODULE_NAME_2, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['MODULE_NAME', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_NAME_3'):
            self._single_register_property_test(rut=self.dut.MODULE_NAME_3, address=12, width=32, accesswidth=32, size=4,
                                                rdl_name="ASCII module name, characters 1-4 (first character in bits [31:24]). Null padded to 16 characters in total.",
                                                rdl_desc="ASCII module name, characters 1-4 (first character in bits [31:24]). Null padded to 16 characters in total.",
                                                inst_name='MODULE_NAME_3',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.MODULE_NAME_3, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['MODULE_NAME', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.SCRATCH_REGISTER'):
            self._single_register_property_test(rut=self.dut.SCRATCH_REGISTER, address=16, width=32, accesswidth=32, size=4,
                                                rdl_name="Scratch register for software read/write testing.",
                                                rdl_desc="Scratch register for software read/write testing.",
                                                inst_name='SCRATCH_REGISTER',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.SCRATCH_REGISTER, has_sw_readable=True, has_sw_writable=True,
                                                                                          readable_fields=set(['SCRATCH_REGISTER', ]),
                                                                                          writeable_fields=set(['SCRATCH_REGISTER', ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.MODULE_REVISION'):
            self._single_register_property_test(rut=self.dut.MODULE_REVISION, address=20, width=32, accesswidth=32, size=4,
                                                rdl_name="Module revision. The core/top module holds the FPGA revision; a lower-level module holds the revision of that module.",
                                                rdl_desc="Module revision. The core/top module holds the FPGA revision; a lower-level module holds the revision of that module.",
                                                inst_name='MODULE_REVISION',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.MODULE_REVISION, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['VERSION_REV','VERSION_MINOR','VERSION_MAJOR','VERSION_ID', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_ENABLE'):
            self._single_register_property_test(rut=self.dut.IRQ_ENABLE, address=24, width=32, accesswidth=32, size=4,
                                                rdl_name="Control register - interrupt enable/mask, active high: bit N = 1 enables interrupt N, bit N = 0 disables (masks) it. All interrupts are disabled after reset (0x0).",
                                                rdl_desc="Control register - interrupt enable/mask, active high: bit N = 1 enables interrupt N, bit N = 0 disables (masks) it. All interrupts are disabled after reset (0x0).",
                                                inst_name='IRQ_ENABLE',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.IRQ_ENABLE, has_sw_readable=True, has_sw_writable=True,
                                                                                          readable_fields=set(['IRQ_ENABLE', ]),
                                                                                          writeable_fields=set(['IRQ_ENABLE', ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_PENDING'):
            self._single_register_property_test(rut=self.dut.IRQ_PENDING, address=28, width=32, accesswidth=32, size=4,
                                                rdl_name="Status register - interrupt pending, sticky bits, active high: bit N = 1 means interrupt N is pending (set on a rising edge of interrupt input N), 0 = not pending. Write 1 to clear, writing 0 has no effect. The module has a single interrupt output signal (active high): the OR of all pending bits whose IRQ_ENABLE bit is 1.",
                                                rdl_desc="Status register - interrupt pending, sticky bits, active high: bit N = 1 means interrupt N is pending (set on a rising edge of interrupt input N), 0 = not pending. Write 1 to clear, writing 0 has no effect. The module has a single interrupt output signal (active high): the OR of all pending bits whose IRQ_ENABLE bit is 1.",
                                                inst_name='IRQ_PENDING',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.IRQ_PENDING, has_sw_readable=True, has_sw_writable=True,
                                                                                          readable_fields=set(['IRQ_PENDING', ]),
                                                                                          writeable_fields=set(['IRQ_PENDING', ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_RAW'):
            self._single_register_property_test(rut=self.dut.IRQ_RAW, address=32, width=32, accesswidth=32, size=4,
                                                rdl_name="Status register - raw interrupt values, active high: bit N shows the live value of interrupt input N (1 = input high, 0 = input low), not sticky.",
                                                rdl_desc="Status register - raw interrupt values, active high: bit N shows the live value of interrupt input N (1 = input high, 0 = input low), not sticky.",
                                                inst_name='IRQ_RAW',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.IRQ_RAW, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['IRQ_RAW', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.IRQ_FORCE'):
            self._single_register_property_test(rut=self.dut.IRQ_FORCE, address=36, width=32, accesswidth=32, size=4,
                                                rdl_name="Control register - interrupt force, active high: write 1 to bit N to emulate interrupt N, write 0 to clear (default 0, nothing forced).",
                                                rdl_desc="Control register - interrupt force, active high: write 1 to bit N to emulate interrupt N, write 0 to clear (default 0, nothing forced).",
                                                inst_name='IRQ_FORCE',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.IRQ_FORCE, has_sw_readable=True, has_sw_writable=True,
                                                                                          readable_fields=set(['IRQ_FORCE', ]),
                                                                                          writeable_fields=set(['IRQ_FORCE', ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_TIME'):
            self._single_register_property_test(rut=self.dut.BUILD_TIME, address=40, width=32, accesswidth=32, size=4,
                                                rdl_name="FPGA build time",
                                                rdl_desc="FPGA build time",
                                                inst_name='BUILD_TIME',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.BUILD_TIME, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['BUILD_TIME', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_DATE'):
            self._single_register_property_test(rut=self.dut.BUILD_DATE, address=44, width=32, accesswidth=32, size=4,
                                                rdl_name="FPGA build date",
                                                rdl_desc="FPGA build date",
                                                inst_name='BUILD_DATE',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.BUILD_DATE, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['BUILD_DATE', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.BUILD_GITHASH'):
            self._single_register_property_test(rut=self.dut.BUILD_GITHASH, address=48, width=32, accesswidth=32, size=4,
                                                rdl_name="Git commit hash (top 32 bits)",
                                                rdl_desc="Git commit hash (top 32 bits)",
                                                inst_name='BUILD_GITHASH',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.BUILD_GITHASH, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['BUILD_GITHASH', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.JENKINS_BUILD_NUMBER'):
            self._single_register_property_test(rut=self.dut.JENKINS_BUILD_NUMBER, address=52, width=32, accesswidth=32, size=4,
                                                rdl_name="Build number from Jenkins automation environment. 0 indicates manual build.",
                                                rdl_desc="Build number from Jenkins automation environment. 0 indicates manual build.",
                                                inst_name='JENKINS_BUILD_NUMBER',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.JENKINS_BUILD_NUMBER, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['JENKINS_BUILD_NUMBER', ]),
                                                                                          writeable_fields=set([ ]) )
        with self.subTest(msg='register: core_revision_csr_rdl.FPGA_UPTIME'):
            self._single_register_property_test(rut=self.dut.FPGA_UPTIME, address=56, width=32, accesswidth=32, size=4,
                                                rdl_name="FPGA up-time in seconds, incrementing.",
                                                rdl_desc="FPGA up-time in seconds, incrementing.",
                                                inst_name='FPGA_UPTIME',
                                                parent_full_inst_name='core_revision_csr_rdl')
            self._single_register_read_and_write_test(rut=self.dut.FPGA_UPTIME, has_sw_readable=True, has_sw_writable=False,
                                                                                          readable_fields=set(['FPGA_UPTIME', ]),
                                                                                          writeable_fields=set([ ]) )
        

    def test_field(self) -> None:
        """
        Check the properties and function (read and write) on the fields both integer and enum
        """
        
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_NAME_0.MODULE_NAME'):
            self._single_field_property_test(fut=self.dut.MODULE_NAME_0.MODULE_NAME, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=0,
                                             rdl_name="Module name characters 13-16",
                                             rdl_desc="Module name characters 13-16",
                                             inst_name='MODULE_NAME',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_NAME_0')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_NAME_0.MODULE_NAME, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_NAME_1.MODULE_NAME'):
            self._single_field_property_test(fut=self.dut.MODULE_NAME_1.MODULE_NAME, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=0,
                                             rdl_name="Module name characters 9-12",
                                             rdl_desc="Module name characters 9-12",
                                             inst_name='MODULE_NAME',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_NAME_1')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_NAME_1.MODULE_NAME, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_NAME_2.MODULE_NAME'):
            self._single_field_property_test(fut=self.dut.MODULE_NAME_2.MODULE_NAME, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=0,
                                             rdl_name="Module name characters 5-8",
                                             rdl_desc="Module name characters 5-8",
                                             inst_name='MODULE_NAME',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_NAME_2')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_NAME_2.MODULE_NAME, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_NAME_3.MODULE_NAME'):
            self._single_field_property_test(fut=self.dut.MODULE_NAME_3.MODULE_NAME, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=1668248165,
                                             rdl_name="Module name characters 1-4",
                                             rdl_desc="Module name characters 1-4",
                                             inst_name='MODULE_NAME',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_NAME_3')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_NAME_3.MODULE_NAME, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.SCRATCH_REGISTER.SCRATCH_REGISTER'):
            self._single_field_property_test(fut=self.dut.SCRATCH_REGISTER.SCRATCH_REGISTER, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=305419896,
                                             rdl_name="Scratch value",
                                             rdl_desc="Scratch value",
                                             inst_name='SCRATCH_REGISTER',
                                             parent_full_inst_name='core_revision_csr_rdl.SCRATCH_REGISTER')
            self._single_int_field_read_and_write_test(fut=self.dut.SCRATCH_REGISTER.SCRATCH_REGISTER, is_sw_readable=True, is_sw_writable=True)
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_REVISION.VERSION_REV'):
            self._single_field_property_test(fut=self.dut.MODULE_REVISION.VERSION_REV, lsb=0, msb=7, low=0, high=7, is_volatile=False, default=0,
                                             rdl_name="Revision number",
                                             rdl_desc="Revision number",
                                             inst_name='VERSION_REV',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_REVISION')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_REVISION.VERSION_REV, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_REVISION.VERSION_MINOR'):
            self._single_field_property_test(fut=self.dut.MODULE_REVISION.VERSION_MINOR, lsb=8, msb=15, low=8, high=15, is_volatile=False, default=0,
                                             rdl_name="Minor version number",
                                             rdl_desc="Minor version number",
                                             inst_name='VERSION_MINOR',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_REVISION')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_REVISION.VERSION_MINOR, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_REVISION.VERSION_MAJOR'):
            self._single_field_property_test(fut=self.dut.MODULE_REVISION.VERSION_MAJOR, lsb=16, msb=23, low=16, high=23, is_volatile=False, default=1,
                                             rdl_name="Major version number",
                                             rdl_desc="Major version number",
                                             inst_name='VERSION_MAJOR',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_REVISION')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_REVISION.VERSION_MAJOR, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.MODULE_REVISION.VERSION_ID'):
            self._single_field_property_test(fut=self.dut.MODULE_REVISION.VERSION_ID, lsb=24, msb=31, low=24, high=31, is_volatile=False, default=1,
                                             rdl_name="Reg block ID",
                                             rdl_desc="Reg block ID",
                                             inst_name='VERSION_ID',
                                             parent_full_inst_name='core_revision_csr_rdl.MODULE_REVISION')
            self._single_int_field_read_and_write_test(fut=self.dut.MODULE_REVISION.VERSION_ID, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.IRQ_ENABLE.IRQ_ENABLE'):
            self._single_field_property_test(fut=self.dut.IRQ_ENABLE.IRQ_ENABLE, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=0,
                                             rdl_name="Interrupt enable bits: 1 = enabled, 0 = disabled (default)",
                                             rdl_desc="Interrupt enable bits: 1 = enabled, 0 = disabled (default)",
                                             inst_name='IRQ_ENABLE',
                                             parent_full_inst_name='core_revision_csr_rdl.IRQ_ENABLE')
            self._single_int_field_read_and_write_test(fut=self.dut.IRQ_ENABLE.IRQ_ENABLE, is_sw_readable=True, is_sw_writable=True)
        with self.subTest(msg='field: core_revision_csr_rdl.IRQ_PENDING.IRQ_PENDING'):
            self._single_field_property_test(fut=self.dut.IRQ_PENDING.IRQ_PENDING, lsb=0, msb=31, low=0, high=31, is_volatile=True, default=0,
                                             rdl_name="Interrupt pending bits: 1 = pending, 0 = not pending",
                                             rdl_desc="Interrupt pending bits: 1 = pending, 0 = not pending",
                                             inst_name='IRQ_PENDING',
                                             parent_full_inst_name='core_revision_csr_rdl.IRQ_PENDING')
            self._single_int_field_read_and_write_test(fut=self.dut.IRQ_PENDING.IRQ_PENDING, is_sw_readable=True, is_sw_writable=True)
        with self.subTest(msg='field: core_revision_csr_rdl.IRQ_RAW.IRQ_RAW'):
            self._single_field_property_test(fut=self.dut.IRQ_RAW.IRQ_RAW, lsb=0, msb=31, low=0, high=31, is_volatile=True, default=0,
                                             rdl_name="Raw interrupt bits: 1 = input high, 0 = input low",
                                             rdl_desc="Raw interrupt bits: 1 = input high, 0 = input low",
                                             inst_name='IRQ_RAW',
                                             parent_full_inst_name='core_revision_csr_rdl.IRQ_RAW')
            self._single_int_field_read_and_write_test(fut=self.dut.IRQ_RAW.IRQ_RAW, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.IRQ_FORCE.IRQ_FORCE'):
            self._single_field_property_test(fut=self.dut.IRQ_FORCE.IRQ_FORCE, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=0,
                                             rdl_name="Interrupt force bits: 1 = forced, 0 = not forced (default)",
                                             rdl_desc="Interrupt force bits: 1 = forced, 0 = not forced (default)",
                                             inst_name='IRQ_FORCE',
                                             parent_full_inst_name='core_revision_csr_rdl.IRQ_FORCE')
            self._single_int_field_read_and_write_test(fut=self.dut.IRQ_FORCE.IRQ_FORCE, is_sw_readable=True, is_sw_writable=True)
        with self.subTest(msg='field: core_revision_csr_rdl.BUILD_TIME.BUILD_TIME'):
            self._single_field_property_test(fut=self.dut.BUILD_TIME.BUILD_TIME, lsb=0, msb=23, low=0, high=23, is_volatile=False, default=87848,
                                             rdl_name="Build time",
                                             rdl_desc="Build time",
                                             inst_name='BUILD_TIME',
                                             parent_full_inst_name='core_revision_csr_rdl.BUILD_TIME')
            self._single_int_field_read_and_write_test(fut=self.dut.BUILD_TIME.BUILD_TIME, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.BUILD_DATE.BUILD_DATE'):
            self._single_field_property_test(fut=self.dut.BUILD_DATE.BUILD_DATE, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=539365648,
                                             rdl_name="Build date",
                                             rdl_desc="Build date",
                                             inst_name='BUILD_DATE',
                                             parent_full_inst_name='core_revision_csr_rdl.BUILD_DATE')
            self._single_int_field_read_and_write_test(fut=self.dut.BUILD_DATE.BUILD_DATE, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.BUILD_GITHASH.BUILD_GITHASH'):
            self._single_field_property_test(fut=self.dut.BUILD_GITHASH.BUILD_GITHASH, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=1035465713,
                                             rdl_name="Git hash",
                                             rdl_desc="Git hash",
                                             inst_name='BUILD_GITHASH',
                                             parent_full_inst_name='core_revision_csr_rdl.BUILD_GITHASH')
            self._single_int_field_read_and_write_test(fut=self.dut.BUILD_GITHASH.BUILD_GITHASH, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.JENKINS_BUILD_NUMBER.JENKINS_BUILD_NUMBER'):
            self._single_field_property_test(fut=self.dut.JENKINS_BUILD_NUMBER.JENKINS_BUILD_NUMBER, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=0,
                                             rdl_name="Jenkins build number",
                                             rdl_desc="Jenkins build number",
                                             inst_name='JENKINS_BUILD_NUMBER',
                                             parent_full_inst_name='core_revision_csr_rdl.JENKINS_BUILD_NUMBER')
            self._single_int_field_read_and_write_test(fut=self.dut.JENKINS_BUILD_NUMBER.JENKINS_BUILD_NUMBER, is_sw_readable=True, is_sw_writable=False)
        with self.subTest(msg='field: core_revision_csr_rdl.FPGA_UPTIME.FPGA_UPTIME'):
            self._single_field_property_test(fut=self.dut.FPGA_UPTIME.FPGA_UPTIME, lsb=0, msb=31, low=0, high=31, is_volatile=False, default=0,
                                             rdl_name="Up-time in seconds",
                                             rdl_desc="Up-time in seconds",
                                             inst_name='FPGA_UPTIME',
                                             parent_full_inst_name='core_revision_csr_rdl.FPGA_UPTIME')
            self._single_int_field_read_and_write_test(fut=self.dut.FPGA_UPTIME.FPGA_UPTIME, is_sw_readable=True, is_sw_writable=False)

    def test_addrmap(self) -> None:
        """
        Check the properties on the addrmaps files
        """

        
        with self.subTest(msg='addrmap: top_node'):
            self._single_addrmap_property_test(dut=self.dut,
                                               size=60,
                                               rdl_name="64 KB: AXI4 Lite registers with the revision and build information of the FPGA.",
                                               rdl_desc="64 KB: AXI4 Lite registers with the revision and build information of the FPGA.",
                                               inst_name='core_revision_csr_rdl',
                                               parent_full_inst_name=None)
            self._test_addrmap_iterators(dut=self.dut,
                                         writeable_registers=NodeIterators('SCRATCH_REGISTER','IRQ_ENABLE','IRQ_PENDING','IRQ_FORCE',),
                                         readable_registers=NodeIterators('MODULE_NAME_0','MODULE_NAME_1','MODULE_NAME_2','MODULE_NAME_3','SCRATCH_REGISTER','MODULE_REVISION','IRQ_ENABLE','IRQ_PENDING','IRQ_RAW','IRQ_FORCE','BUILD_TIME','BUILD_DATE','BUILD_GITHASH','JENKINS_BUILD_NUMBER','FPGA_UPTIME',),
                                         sections=NodeIterators(),
                                         memories=NodeIterators())
        


        # test all the address maps
        

    def test_regfile(self) -> None:
        """
        Check the properties on the register files
        """

        # test all the register files
        

    

    def test_array_slicing(self) -> None:
        """
        Check slicing into array
        """
        full_slice:NodeArray
        



class core_revision_csr_rdl_block_access(core_revision_csr_rdl_TestCase_BlockAccess): # type: ignore[valid-type,misc]
    """
    tests for all the block access methods
    """

    

    def test_register_array_context_manager(self) -> None:
        """
        Walk the register map and check that register map context managers work correctly
        """
        

if __name__ == '__main__':

    unittest.main()