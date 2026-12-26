

"""
Python Wrapper for the core_revision_csr_rdl register model

This code was generated from the PeakRDL-python package version 4.0.0

"""





from .lib import NormalCallbackSet

from .reg_model.core_revision_csr_rdl import core_revision_csr_rdl_cls
from .sim.core_revision_csr_rdl import core_revision_csr_rdl_simulator_cls

if __name__ == '__main__':

    sim = core_revision_csr_rdl_simulator_cls(address=0)

    # create an instance of the class
    reg_model = core_revision_csr_rdl_cls(callbacks=NormalCallbackSet(read_callback=sim.read,
                                                                       write_callback=sim.write))