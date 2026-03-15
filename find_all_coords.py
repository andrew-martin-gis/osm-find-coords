import os
import xml.etree.ElementTree as ET
import csv

csv_filename = "all_site_coords.csv"
with open(csv_filename, 'w', newline='') as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow(["Filename", "Portal Coord"])

    osm_files = [file for file in os.listdir() if file.endswith(".osm")]
    osm_files.sort(key=lambda x: tuple(int(part) if part.isdigit() else part.zfill(10) for part in x.split('-')))  

    for file in osm_files:
        try:
            tree = ET.parse(file)
            root = tree.getroot()
            
            bounds = root.find('bounds')
            minlat = bounds.get('minlat')
            minlon = bounds.get('minlon')
            maxlat = bounds.get('maxlat')
            maxlon = bounds.get('maxlon')

            conv_c1 = format(float(minlon), ".7f")
            conv_c2 = format(float(minlat), ".7f")
            conv_c3 = format(float(maxlon), ".7f")
            conv_c4 = format(float(maxlat), ".7f")
            
            portal_coord = f"{conv_c1},{conv_c2},{conv_c3},{conv_c4}"

            csv_writer.writerow([file, portal_coord])

        except ET.ParseError as e:
            print(f"Error parsing file {file}: {e}")
            continue

print(f"CSV file '{csv_filename}' has been created with portal coordinates.")