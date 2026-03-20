import rasterio
import numpy as np

def compute_ndvi(red_path, nir_path):
    with rasterio.open(red_path) as red_src:
        red = red_src.read(1).astype("float32")
        meta = red_src.meta.copy()

    with rasterio.open(nir_path) as nir_src:
        nir = nir_src.read(1).astype("float32")

    # Avoid division by zero
    np.seterr(divide='ignore', invalid='ignore')

    ndvi = (nir - red) / (nir + red)

    # Replace invalid values with 0
    ndvi[np.isnan(ndvi)] = 0

    return ndvi, meta