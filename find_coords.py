import os
import xml.etree.ElementTree as ET

site_num = input("Enter the site number: ")
bldg_num = input("Enter the building number: ")
file_name = f"{site_num}-{bldg_num}"

filenames = []

for file in os.listdir():
  if file.startswith(file_name):
    filenames.append(file)

filenames.sort()

for filename in filenames:
  tree = ET.parse(filename)
  root = tree.getroot()
  floor_id_tags = root.findall("tag[@k='floor_id']")

  for tag in floor_id_tags:
    print(f"{site_num}-{bldg_num}-{tag.get('v')}:")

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
  print(portal_coord)