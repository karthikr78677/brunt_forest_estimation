
import rasterio
import numpy as np
from rasterio.enums import Resampling

def compute_nbr(nir_path, swir_path):

    with rasterio.open(nir_path) as nir_src:
        nir = nir_src.read(1).astype("float32")
        meta = nir_src.meta

    with rasterio.open(swir_path) as swir_src:
        swir = swir_src.read(
            1,
            out_shape=(nir.shape[0], nir.shape[1]),
            resampling=Resampling.bilinear
        ).astype("float32")

    np.seterr(divide='ignore', invalid='ignore')

    nbr = (nir - swir) / (nir + swir)

    return nbr, meta





