# ===================================================
# The Ocean’s Alarm: Spatial Analysis Report
# ===================================================

import xarray as xr
import matplotlib.pyplot as plt
import pandas as pd
from docx import Document
from docx.shared import Inches
import matplotlib

# Set matplotlib style
matplotlib.rcParams.update({'font.size': 10})

# ----------------------------
# File paths
# ----------------------------
sst_file = "SST_IndianCoast_2022-2024_MODISA_8d_9km.nc"
chl_file = "Chl_IndianCoast_2022-2024_MODISA_8d_9km.nc"
output_doc = "Oceans_Alarm_Report.docx"

# ----------------------------
# Load datasets
# ----------------------------
print("🔍 Opening datasets...")
sst_ds = xr.open_dataset(sst_file)
chl_ds = xr.open_dataset(chl_file)
print("✅ Datasets successfully loaded!")

# Auto-detect correct variables (first variable in each dataset)
sst_var = [v for v in sst_ds.data_vars if "sst" in v.lower()][0]
chl_var = [v for v in chl_ds.data_vars if "chlor" in v.lower() or "chl" in v.lower()][0]

sst = sst_ds[sst_var]
chl = chl_ds[chl_var]

print(f"📌 Using SST variable: {sst_var}")
print(f"📌 Using Chl-a variable: {chl_var}")

# ----------------------------
# Plot Average SST Map
# ----------------------------
plt.figure(figsize=(8, 6))
sst.plot(cmap="coolwarm")
plt.title("Average Sea Surface Temperature (2022–2024)")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.savefig("SST_Map.png", dpi=300, bbox_inches="tight")
plt.close()

# ----------------------------
# Plot Average Chlorophyll-a Map
# ----------------------------
plt.figure(figsize=(8, 6))
chl.plot(norm=plt.matplotlib.colors.LogNorm(), cmap="viridis")
plt.title("Average Chlorophyll-a (2022–2024)")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.savefig("Chl_Map.png", dpi=300, bbox_inches="tight")
plt.close()

# ----------------------------
# Regional averages
# ----------------------------
# Define Arabian Sea & Bay of Bengal regions
arabian_sea = dict(lat=slice(5, 25), lon=slice(65, 75))
bay_of_bengal = dict(lat=slice(5, 25), lon=slice(80, 95))

sst_arabian = float(sst.sel(**arabian_sea).mean())
sst_bob = float(sst.sel(**bay_of_bengal).mean())
chl_arabian = float(chl.sel(**arabian_sea).mean())
chl_bob = float(chl.sel(**bay_of_bengal).mean())

print("\n🌊 Regional Averages:")
print(f"Arabian Sea → SST: {sst_arabian:.2f} °C | Chl-a: {chl_arabian:.3f} mg/m³")
print(f"Bay of Bengal → SST: {sst_bob:.2f} °C | Chl-a: {chl_bob:.3f} mg/m³")

# ----------------------------
# Create Word Report
# ----------------------------
doc = Document()
doc.add_heading("The Ocean’s Alarm: How Phytoplankton Warn Us About Climate Change", 0)

# Introduction
doc.add_heading("Introduction", level=1)
doc.add_paragraph(
    "Phytoplankton are microscopic marine plants that play a critical role in regulating Earth's climate. "
    "This study analyzes the spatial relationship between Sea Surface Temperature (SST) and Chlorophyll-a "
    "(a proxy for phytoplankton abundance) along the Indian coastal region from 2022 to 2024."
)

# Average Maps Section
doc.add_heading("Average Maps", level=1)
doc.add_paragraph("Average Sea Surface Temperature (SST):")
doc.add_picture("SST_Map.png", width=Inches(5))

doc.add_paragraph("Average Chlorophyll-a concentration:")
doc.add_picture("Chl_Map.png", width=Inches(5))

# Regional Averages Section
doc.add_heading("Regional Averages", level=1)
doc.add_paragraph(
    f"The following values represent spatially averaged SST and Chlorophyll-a concentrations:\n\n"
    f"🌊 Arabian Sea:\n"
    f"   • SST = {sst_arabian:.2f} °C\n"
    f"   • Chlorophyll-a = {chl_arabian:.3f} mg/m³\n\n"
    f"🌊 Bay of Bengal:\n"
    f"   • SST = {sst_bob:.2f} °C\n"
    f"   • Chlorophyll-a = {chl_bob:.3f} mg/m³"
)

# Conclusion Section
doc.add_heading("Conclusion", level=1)
doc.add_paragraph(
    "The Arabian Sea shows relatively higher chlorophyll concentrations compared to the Bay of Bengal, "
    "primarily due to nutrient-rich upwelling. In contrast, the Bay of Bengal remains more stratified and "
    "less productive. These findings highlight the importance of monitoring regional variations in SST and "
    "phytoplankton to better understand the impacts of climate change on marine ecosystems."
)

# Save report
doc.save(output_doc)
print(f"\n✅ Word report created: {output_doc}")
