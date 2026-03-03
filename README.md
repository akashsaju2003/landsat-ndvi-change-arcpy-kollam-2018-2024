NDVI-Based Vegetation Change Analysis of Kollam District (2018–2024)

Overview



This project evaluates vegetation change in Kollam district, Kerala, India, between 2018 and 2024 using Landsat 8 Level-2 Surface Reflectance imagery and NDVI analysis.



The workflow integrates ArcGIS Pro geoprocessing tools and ArcPy automation to ensure analytical consistency, reproducibility, and efficient raster processing.



Objectives



Generate True Color composites for visual land cover interpretation



Calculate NDVI for 2018 and 2024



Reclassify NDVI into vegetation density classes



Perform zonal statistics to quantify vegetation conditions



Detect vegetation change between 2018 and 2024



Study Area



Location: Kollam District, Kerala, India



Projection: WGS 84 / UTM Zone 43N



Data Used



Satellite: Landsat 8 OLI



Product: Level-2 Surface Reflectance



Source: USGS Earth Explorer



Dates:



February 2018



February 2024



Bands used:



Band 5 (NIR)



Band 4 (Red)



Band 3 (Green)



Band 2 (Blue)



Methodology Summary

1\. Data Preparation



The 2018 dataset covered the entire district within a single scene; no mosaicking was required.



The 2024 dataset consisted of two adjacent scenes. These were mosaicked manually using the Mosaic To New Raster tool in ArcGIS Pro.



2\. Clipping



All rasters were clipped to the Kollam district boundary.



3\. True Color Composite



True Color images were generated using ArcPy with the following band combination:



Red → Band 4



Green → Band 3



Blue → Band 2



4\. NDVI Calculation



NDVI was calculated using the standard formula:



NDVI = (NIR − Red) / (NIR + Red)



Where:



NIR = Band 5



Red = Band 4



NDVI computation was automated using ArcPy raster operations.



5\. Reclassification



NDVI rasters were reclassified into five vegetation density classes to improve interpretability.



6\. Zonal Statistics



Zonal Statistics as Table was performed using ArcPy to extract:



Mean



Minimum



Maximum



Standard Deviation



The district boundary was treated as a single zone.



7\. Change Detection



Vegetation change was assessed by generating an NDVI difference raster using ArcGIS Pro:



NDVI Change = NDVI 2024 − NDVI 2018



Percentage change was calculated using zonal mean values.



Results



Mean NDVI Values:



2018: 0.306



2024: 0.295



Difference:



−0.011



Percentage Change:



−3.53%



The analysis indicates a slight decline in vegetation density across Kollam district between 2018 and 2024.



Role of ArcPy



ArcPy was used to automate:



Raster listing and management



Clipping operations



True Color composite generation



NDVI calculation



Reclassification



Zonal statistics



While mosaicking (2024) and NDVI difference raster generation were performed directly in ArcGIS Pro, the majority of the workflow was automated to ensure reproducibility and reduce manual processing errors

NDVI-Based Vegetation Change Analysis of Kollam District (2018–2024)

Overview



This project evaluates vegetation change in Kollam district, Kerala, India, between 2018 and 2024 using Landsat 8 Level-2 Surface Reflectance imagery and NDVI analysis.



The workflow integrates ArcGIS Pro geoprocessing tools and ArcPy automation to ensure analytical consistency, reproducibility, and efficient raster processing.



Objectives



Generate True Color composites for visual land cover interpretation



Calculate NDVI for 2018 and 2024



Reclassify NDVI into vegetation density classes



Perform zonal statistics to quantify vegetation conditions



Detect vegetation change between 2018 and 2024



Study Area



Location: Kollam District, Kerala, India



Projection: WGS 84 / UTM Zone 43N



Data Used



Satellite: Landsat 8 OLI



Product: Level-2 Surface Reflectance



Source: USGS EarthExplorer



Dates:



February 2018



February 2024



Bands used:



Band 5 (NIR)



Band 4 (Red)



Band 3 (Green)



Band 2 (Blue)



Methodology Summary

1\. Data Preparation



The 2018 dataset covered the entire district within a single scene; no mosaicking was required.



The 2024 dataset consisted of two adjacent scenes. These were mosaicked manually using the Mosaic To New Raster tool in ArcGIS Pro.



2\. Clipping



All rasters were clipped to the Kollam district boundary.



3\. True Color Composite



True Color images were generated using ArcPy with the following band combination:



Red → Band 4



Green → Band 3



Blue → Band 2



4\. NDVI Calculation



NDVI was calculated using the standard formula:



NDVI = (NIR − Red) / (NIR + Red)



Where:



NIR = Band 5



Red = Band 4



NDVI computation was automated using ArcPy raster operations.



5\. Reclassification



NDVI rasters were reclassified into five vegetation density classes to improve interpretability.



6\. Zonal Statistics



Zonal Statistics as Table was performed using ArcPy to extract:



Mean



Minimum



Maximum



Standard Deviation



The district boundary was treated as a single zone.



7\. Change Detection



Vegetation change was assessed by generating an NDVI difference raster using ArcGIS Pro:



NDVI Change = NDVI 2024 − NDVI 2018



Percentage change was calculated using zonal mean values.



Results



Mean NDVI Values:



2018: 0.306



2024: 0.295



Difference:



−0.011



Percentage Change:



−3.53%



The analysis indicates a slight decline in vegetation density across Kollam district between 2018 and 2024.



Role of ArcPy



ArcPy was used to automate:



Raster listing and management



Clipping operations



True Color composite generation



NDVI calculation



Reclassification



Zonal statistics



While mosaicking (2024) and NDVI difference raster generation were performed directly in ArcGIS Pro, the majority of the workflow was automated to ensure reproducibility and reduce manual processing errors

Software Used



ArcGIS Pro



ArcPy (Python)



ArcMap



Microsoft Excel



Conclusion



This project demonstrates the integration of remote sensing analysis and geospatial automation for vegetation monitoring. The combined use of ArcGIS Pro tools and ArcPy scripting ensures methodological transparency, reproducibility, and scalability for future environmental studies.

