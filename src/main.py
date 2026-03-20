# from nbr import compute_nbr
# from classify import classify_dnbr
# from shapefile_generator import mask_to_shapefile
# import numpy as np
# import os
# from visualize import visualize

# # ----------------------------
# # File Paths
# # ----------------------------
# before_nir = r"C:\Users\HP\Downloads\mini_project\burned_area_forest\data\raw\before\T54HXD_20241103T002701_B08_10m.jp2"
# before_swir = r"C:\Users\HP\Downloads\mini_project\burned_area_forest\data\raw\before\T54HXD_20241103T002701_B12_20m.jp2"

# after_nir = r"C:\Users\HP\Downloads\mini_project\burned_area_forest\data\raw\after\T54HXD_20250325T002721_B08_10m.jp2"
# after_swir = r"C:\Users\HP\Downloads\mini_project\burned_area_forest\data\raw\after\T54HXD_20250325T002721_B12_20m.jp2"

# # ----------------------------
# # Compute NBR
# # ----------------------------
# nbr_before, meta = compute_nbr(before_nir, before_swir)
# nbr_after, _ = compute_nbr(after_nir, after_swir)

# # ----------------------------
# # Compute dNBR & Severity
# # ----------------------------
# dnbr, burned_mask,severity = classify_dnbr(nbr_before, nbr_after)

# print("dNBR Min:", np.nanmin(dnbr))
# print("dNBR Max:", np.nanmax(dnbr))
# print("dNBR Mean:", np.nanmean(dnbr))

# # ----------------------------
# # Area per Severity Class
# # ----------------------------
# unique, counts = np.unique(severity, return_counts=True)

# print("\nSeverity Area (ha):")
# pixel_area_ha = (10 * 10) / 10000  # 10m resolution

# for u, c in zip(unique, counts):
#     area = c * pixel_area_ha

#     if u == 0:
#         label = "Unburned"
#     elif u == 1:
#         label = "Low"
#     elif u == 2:
#         label = "Moderate"
#     elif u == 3:
#         label = "High"
#     else:
#         label = "Unknown"

#     print(f"{label}: {area:.2f} ha")

# # ----------------------------
# # Save Shapefile (Moderate + High only)
# # ----------------------------
# burned_mask = severity >= 2   # Moderate + High

# # os.makedirs("burned_area_forest/output/shapefiles", exist_ok=True)
# os.makedirs("burned_area_forest/output/shapefiles", exist_ok=True)




# mask_to_shapefile(
#     burned_mask,
#     dnbr,
#     meta,
#     "burned_area_forest/output/shapefiles/dnbr_burned.shp",
#     min_area_ha=5,
#     before_date="2024-11-03",
#     after_date="2025-03-25",
#     threshold=0.35,
#     sensor="Sentinel-2",
# )

# # ----------------------------
# # Save Visualization Image
# # ----------------------------

# visualize(nbr_before, nbr_after, dnbr, severity)














import os
import numpy as np

from src.nbr import compute_nbr
from src.classify import classify_dnbr
from src.shapefile_generator import mask_to_shapefile
from src.visualize import visualize


def run_analysis(
    before_nir_path,
    before_swir_path,
    after_nir_path,
    after_swir_path,
    before_date,
    after_date,
):
    """
    Runs full burned area estimation pipeline.
    Returns area statistics.
    """

    # ----------------------------
    # Compute NBR
    # ----------------------------
    nbr_before, meta = compute_nbr(before_nir_path, before_swir_path)
    nbr_after, _ = compute_nbr(after_nir_path, after_swir_path)

    # ----------------------------
    # Compute dNBR & Severity
    # ----------------------------
    dnbr, burned_mask, severity = classify_dnbr(nbr_before, nbr_after)

    print("dNBR Min:", np.nanmin(dnbr))
    print("dNBR Max:", np.nanmax(dnbr))
    print("dNBR Mean:", np.nanmean(dnbr))

    # ----------------------------
    # Area per Severity Class
    # ----------------------------
    unique, counts = np.unique(severity, return_counts=True)

    pixel_area_ha = (10 * 10) / 10000  # 10m resolution

    area_stats = {}

    for u, c in zip(unique, counts):
        area = c * pixel_area_ha

        if u == 0:
            label = "Unburned"
        elif u == 1:
            label = "Low"
        elif u == 2:
            label = "Moderate"
        elif u == 3:
            label = "High"
        else:
            label = "Unknown"

        area_stats[label] = round(area, 2)

        print(f"{label}: {area:.2f} ha")

    # ----------------------------
    # Save Shapefile (Moderate + High only)
    # ----------------------------
    burned_mask = severity >= 2

    os.makedirs("output/shapefiles", exist_ok=True)

    shapefile_path = "output/shapefiles/dnbr_burned.shp"

    mask_to_shapefile(
        burned_mask,
        dnbr,
        meta,
        shapefile_path,
        min_area_ha=5,
        before_date=before_date,
        after_date=after_date,
        threshold=0.35,
        sensor="Sentinel-2",
    )

    # ----------------------------
    # Save Visualization Images
    # ----------------------------
    os.makedirs("app/static/images", exist_ok=True)

    visualize(
        nbr_before,
        nbr_after,
        dnbr,
        severity,
        output_folder="app/static/images"
    )

    return area_stats