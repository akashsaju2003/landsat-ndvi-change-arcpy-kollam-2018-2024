#Define workspace and list raster bands
import arcpy
import os
raster_folder=r"C:\GIS\NDVI analysis using Arcpy project\Kollam 2024\working folder"
arcpy.env.workspace = raster_folder
arcpy.env.overwriteOutput = True
raster_list = arcpy.ListRasters()
raster_list = [r for r in raster_list if r.lower().endswith('.tif')]
print("Raster Bands:",raster_list)
#Creating true color image
true_color_image = os.path.join(raster_folder,"Kollam124_TrueColor.tif")
if arcpy.Exists(true_color_image):
    arcpy.management.Delete(true_color_image)
print("Creating true color image....")
arcpy.management.CompositeBands([os.path.join(raster_folder,f) for f in raster_list if "B4" in f or "B3" in f or "B2" in f],true_color_image)
print("True color image created successfully at:",true_color_image)
#Clipping True color image to Kollam district
clip_shapefile = r"C:\GIS\NDVI analysis using Arcpy project\kollam_district.shp"
clipped_raster = os.path.join(raster_folder,"Clipped_TCI_Kollam24.tif")
arcpy.management.Clip(true_color_image,"",clipped_raster,clip_shapefile,"","ClippingGeometry")
#Calculating NDVI
band5_path = os.path.join(raster_folder,"Kollam24_B5.tif")
band4_path = os.path.join(raster_folder,"Kollam24_B4.tif")
if not (arcpy.Exists(band5_path) and arcpy.Exists(band4_path)):
    raise FileNotFoundError("One or more bands missing!")
nir = arcpy.sa.Raster(band5_path)
red = arcpy.sa.Raster(band4_path)
ndvi = arcpy.sa.Float(nir-red)/(nir+red)
ndvi_raster = os.path.join(raster_folder,"NDVI_Kollam24.tif")
ndvi.save(ndvi_raster)
print("NDVI raster created successfully at:",ndvi_raster)
#Clipping NDVI raster to Kollam district
clip_shapefile = r"C:\GIS\NDVI analysis using Arcpy project\kollam_district.shp"
clipped_raster = os.path.join(raster_folder,"Clipped_NDVI_Kollam24.tif")
arcpy.management.Clip(ndvi_raster,"",clipped_raster,clip_shapefile,"","ClippingGeometry")
print("NDVI clipped to study area successfully")
#Reclassify NDVI based on vegetation density
import numpy as np
reclass_scheme = arcpy.sa.RemapRange([
    [-1.0,0.0,1],
    [0.0,0.2,2],
    [0.2,0.4,3],
    [0.4,0.5,4],
    [0.5,1.0,5]
])
reclass_ndvi = arcpy.sa.Reclassify(clipped_raster,"VALUE",reclass_scheme)
reclass_ndvi_raster = os.path.join(raster_folder,"Reclassified_NDVI_Kollam24.tif")
reclass_ndvi.save(reclass_ndvi_raster)
print("Reclassified NDVI raster created successfully at:",reclass_ndvi_raster)
#Calculating zonal statistics
zone_shapefile = r"C:\GIS\NDVI analysis using Arcpy project\kollam_district.shp"
output_table = os.path.join(raster_folder,"NDVI_ZonalStats_Kollam24.dbf")
zone_field = "OBJECTID"
arcpy.sa.ZonalStatisticsAsTable(zone_shapefile,zone_field,clipped_raster,output_table,"DATA","ALL")
print("Zonal statistics calculated successfully.Output table created at:",output_table) 
