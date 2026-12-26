


"""
Unit Tests for the core_revision_csr_rdl register model Python Wrapper

This code was generated from the PeakRDL-python package version 4.0.0
"""








import unittest
import random

from ..lib import RegisterWriteVerifyError

from ..lib import NormalCallbackSet



from ..reg_model import RegModel
from ..sim import Simulator
from ..sim_lib.simulator import BaseSimulator

from ..sim_lib.dummy_callbacks import dummy_read as read_addr_space
from ..sim_lib.dummy_callbacks import dummy_write as write_addr_space
from ..sim_lib.dummy_callbacks import dummy_read_block as read_block_addr_space
from ..sim_lib.dummy_callbacks import dummy_write_block as write_block_addr_space

from ..lib_test import LibTestBase as TestCaseBase
BlockTestBase = unittest.TestCase


from ..lib import SystemRDLEnum, SystemRDLEnumEntry


def read_callback(addr: int, width: int, accesswidth: int) -> int:
    return read_addr_space(addr=addr, width=width, accesswidth=accesswidth)

def read_block_callback(addr: int, width: int, accesswidth: int, length: int) -> list[int]:
    return read_block_addr_space(addr=addr, width=width, accesswidth=accesswidth, length=length)

def write_callback(addr: int, width: int, accesswidth: int,  data: int) -> None:
    write_addr_space(addr=addr, width=width, accesswidth=accesswidth, data=data)

def write_block_callback(addr: int, width: int, accesswidth: int,  data: list[int]) -> None:
    write_block_addr_space(addr=addr, width=width, accesswidth=accesswidth, data=data)

def random_enum_reg_value(enum_class: type[SystemRDLEnum]) -> SystemRDLEnum:
    return random.choice(list(enum_class))


class core_revision_csr_rdl_TestCase(TestCaseBase): # type: ignore[valid-type,misc]

    def read_callback(self, addr: int, width: int, accesswidth: int) -> int:
        return self.sim.read(addr=addr, width=width, accesswidth=accesswidth)

    def write_callback(self, addr: int, width: int, accesswidth: int,  data: int) -> None:
        return self.sim.write(addr=addr, width=width, accesswidth=accesswidth, data=data)

    @property
    def simulator_instance(self) -> BaseSimulator:
        return self.sim

    def setUp(self) -> None:
        self.sim = Simulator(address=0)
        self.dut = RegModel(callbacks=NormalCallbackSet(read_callback=self.outer_read_callback,
                                                          write_callback=self.outer_write_callback))

class core_revision_csr_rdl_TestCase_BlockAccess(BlockTestBase): # type: ignore[valid-type,misc]

    def setUp(self) -> None:
        self.dut = RegModel(callbacks=NormalCallbackSet(read_callback=read_callback,
                                                          write_callback=write_callback,
                                                          read_block_callback=read_block_callback,
                                                          write_block_callback=write_block_callback))


if __name__ == '__main__':
    pass



