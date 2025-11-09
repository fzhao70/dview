# dview - Scientific Data File Viewer

A fast and easy-to-use command line tool to quickly inspect scientific data file formats.

## Quick Start

```bash
# Install
pip install -e .

# Use it
dview mydata.npy
```

That's it! See below for more details.

## Features

- Quick inspection of scientific data files without writing code
- Support for multiple popular scientific data formats
- View header/metadata information or full data content
- Process multiple files at once
- Simple command-line interface

## Installation

### Method 1: Install as Python Package (Recommended)

This method allows you to use `dview` from anywhere:

```bash
pip install -e .
```

Then use it from anywhere:
```bash
dview data.npy
```

### Method 2: Build Standalone Binary

This creates a standalone executable that doesn't require Python to be installed:

```bash
python build.py
```

Then use it:
```bash
# On Linux/Mac
./dview data.npy

# On Windows
dview.exe data.npy
```

### Method 3: Direct Installation from Source

```bash
pip install numpy h5py netCDF4 scipy
python src/dview/dview.py data.npy
```

## Usage

Basic usage:
```bash
# View header information only
dview data.npy

# View header and all data
dview -a data.npy

# View multiple files at once
dview data.h5 data.nc data.npy

# Get help
dview -h

# Check version
dview -v
```

### Supported File Formats

- **NumPy arrays** (.npy) - Shows dtype, shape, and dimensions
- **NumPy compressed arrays** (.npz) - Shows all variables with their properties
- **HDF5 files** (.h5, .hdf5) - Shows complete file structure and attributes
- **NetCDF files** (.nc, .netcdf) - Shows dimensions, variables, and global attributes
- **MATLAB files** (.mat) - Supports v4 (Level 1.0), v6 and v7 to 7.2 matfiles

### Command Line Options

```
usage: dview [-h] [-a] [-v] files [files ...]

positional arguments:
  files            One or more files to inspect

optional arguments:
  -h, --help       Show this help message and exit
  -a, --all        Show all data in addition to header information
  -v, --version    Show program's version number and exit
```

## Examples

```bash
# Quickly check the shape of a numpy array
dview experiment_data.npy

# View all data in a small HDF5 file
dview -a results.h5

# Inspect multiple files in one command
dview model_weights.npy training_data.h5 config.mat

# Check NetCDF file structure
dview climate_data.nc
```

## Requirements

- Python 3.7+
- numpy >= 1.19.0
- h5py >= 2.10.0
- netCDF4 >= 1.5.0
- scipy >= 1.5.0

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
