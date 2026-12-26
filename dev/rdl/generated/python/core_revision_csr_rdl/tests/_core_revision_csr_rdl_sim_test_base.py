


"""
Unit Tests for the core_revision_csr_rdl register model Python Wrapper

This code was generated from the PeakRDL-python package version 4.0.0
"""






import unittest


from ..lib import RegisterWriteVerifyError

from ..lib import NormalCallbackSet


from ._core_revision_csr_rdl_test_base import core_revision_csr_rdl_TestCase, core_revision_csr_rdl_TestCase_BlockAccess

from ..reg_model import RegModel
from ..sim import Simulator


TestCaseBase = unittest.TestCase


class core_revision_csr_rdl_SimTestCase_BlockAccess(TestCaseBase): # type: ignore[valid-type,misc]

    def setUp(self) -> None:
        self.sim = Simulator(address=0)
        self.dut = RegModel(callbacks=NormalCallbackSet(read_callback=self.sim.read,
                                                          write_callback=self.sim.write,
                                                          read_block_callback=self.sim.read_block,
                                                          write_block_callback=self.sim.write_block))




if __name__ == '__main__':
    pass