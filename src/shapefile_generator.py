
import rasterio
import geopandas as gpd
import numpy as np
from rasterio.features import shapes
from shapely.geometry import shape


def get_severity(d):
    if d < 0.1:
        return "unburned"
    elif d < 0.27:
        return "low"
    elif d < 0.44:
        return "moderate"
    else:
        return "high"


def mask_to_shapefile(
    burned_mask,
    dnbr,
    meta,
    out_path,
    min_area_ha=5,
    before_date="2024-11-03",
    after_date="2025-03-25",
    threshold=0.35,
    sensor="Sentinel-2",
):

    transform = meta["transform"]
    crs = meta["crs"]

    pixel_area = abs(transform.a * transform.e)  # m² per pixel
    pixel_area_ha = pixel_area / 10000

    results = []
    polygon_id = 1

    # ---------- Extract polygons ----------
    features = list(
        shapes(
            burned_mask.astype(np.uint8),
            mask=burned_mask,
            transform=transform,
        )
    )

    total = len(features)
    print("Total raw polygons:", total)

    # ---------- Loop ----------
    for i, (geom, val) in enumerate(features):

        if i % 50 == 0:
            print(f"Processing {i}/{total}")

        if val == 0:
            continue

        polygon = shape(geom)

        # ---------- FAST bounding box crop ----------
        minx, miny, maxx, maxy = polygon.bounds

        try:
            row_min, col_min = ~transform * (minx, maxy)
            row_max, col_max = ~transform * (maxx, miny)
        except:
            continue

        row_min = int(max(row_min, 0))
        col_min = int(max(col_min, 0))
        row_max = int(min(row_max, dnbr.shape[0]))
        col_max = int(min(col_max, dnbr.shape[1]))

        if row_max <= row_min or col_max <= col_min:
            continue

        sub = dnbr[row_min:row_max, col_min:col_max]

        if sub.size == 0:
            continue

        values = sub[~np.isnan(sub)]

        if len(values) == 0:
            continue

        pixel_count = len(values)

        area_ha = pixel_count * pixel_area_ha

        if area_ha < min_area_ha:
            continue

        dnbr_mean = float(np.mean(values))
        dnbr_max = float(np.max(values))

        severity = get_severity(dnbr_mean)

        centroid = polygon.centroid

        results.append(
            {
                "geometry": polygon,
                "id": polygon_id,
                "area_ha": area_ha,
                "severity": severity,
                "dnbr_mean": dnbr_mean,
                "dnbr_max": dnbr_max,
                "pixels": pixel_count,
                "before_dt": before_date,
                "after_dt": after_date,
                "thresh": threshold,
                "sensor": sensor,
                "cent_x": centroid.x,
                "cent_y": centroid.y,
            }
        )

        polygon_id += 1

    # ---------- Save ----------
    gdf = gpd.GeoDataFrame(results, crs=crs)

    print("Final polygon count:", len(gdf))
    print("Total burned area (ha):", gdf["area_ha"].sum())

    gdf.to_file(out_path)

    print("Shapefile saved:", out_path)