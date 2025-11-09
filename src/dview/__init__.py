"""dview - Scientific Data File Viewer

A command line tool to quickly inspect scientific data file formats including
NumPy arrays, HDF5, NetCDF, and MATLAB files.
"""

__version__ = "1.0.0"

from .dview import (
    inspect_npy,
    inspect_npz,
    inspect_hdf5,
    inspect_netcdf,
    inspect_mat,
    main
)

__all__ = [
    'inspect_npy',
    'inspect_npz',
    'inspect_hdf5',
    'inspect_netcdf',
    'inspect_mat',
    'main'
]
