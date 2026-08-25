### File handling tools
import os, glob
from astropy.io import fits
from astropy.table import Table

### Manipulating arrays
import numpy as np

from sesamme.models import load_ionization_table, load_ssp_cube

iontable = load_ionization_table("/home/vital/Astrodata/pystarburst99/compiled_spectra_v1/pySB99_ionization_Qtable_v1.txt")

modelcube = load_ssp_cube("/home/vital/Astrodata/pystarburst99/compiled_spectra_v1/pySB99_SSP_Grid_v1.fits")
