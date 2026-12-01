# TROSAT Base

[![PyPI Version](https://img.shields.io/pypi/v/trosat-base.svg)](https://pypi.org/project/trosat-base/)
[![Python Versions](https://img.shields.io/pypi/pyversions/trosat-base.svg)](https://pypi.org/project/trosat-base/)
[![License](https://img.shields.io/github/license/hdeneke/trosat-base.svg)](https://github.com/hdeneke/trosat-base/blob/main/LICENSE.txt)
[![Documentation Status](https://readthedocs.org/projects/trosat-base/badge/?version=latest)](https://trosat-base.readthedocs.io/)

This is the base package of the TROPOS Satellite Tools, containing basic functionality
required for the other TROSAT packages.

## Features

- **trosat.pathutil**: Functions for formatting and matching paths
- **trosat.sunpos**: Functions for calculation of the sun position
- **trosat.cfconv**: Functions for creating CF-compliant netCDF files from CF-JSON
- **trosat.cds**: Functions for accessing Copernicus Data Store
- **trosat.coord**: Functions for geographic coordinate calculations
- **trosat.numpy_ext**: Basic numerical functions including bit operations
- **trosat.util**: Various utility functions

## Installation

```bash
pip install trosat-base
```

### Requirements

- Python >= 3.9
- numpy >= 1.20
- netCDF4 >= 1.5
- pandas >= 1.3
- pyproj >= 3.0
- requests >= 2.25
- addict >= 2.4.0
- toolz >= 0.11.0
- jsonpath-ng >= 1.5.0

## Development

To install development dependencies:

```bash
pip install trosat-base[dev]
```

Or for testing only:

```bash
pip install trosat-base[test]
```

## Documentation

Documentation is available at: https://github.com/hdeneke/trosat-base

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the GNU General Public License v3.0 or later (GPL-3.0-or-later).
See the [LICENSE.txt](https://github.com/hdeneke/trosat-base/blob/main/LICENSE.txt) file for details.

## Citation

If you use this software in your research, please cite it using the DOI from the latest release.

## Contact

For questions or support, please open an issue on GitHub or contact:
Hartwig Deneke (deneke@tropos.de)
