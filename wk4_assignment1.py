
'''
Assignment 5 - File Processing Object

Utilizing the Python Image Library (PIL) and the examples provided in the lecture deck, develop a Python script that accurately identifies digital images.

Develop a script that:

1) Prompts the user for a directory path to search

2) Verify that the path provided exists and is a directory

3) Iterate through each file in that directory and examine it using PIL.

4) Generate a prettytable report of your search results (sample shown here)

+---------------------------------------+-
| File                  | Ext  | Format | Width | Height | Mode |
+---------------------------------------+------+--------+-------+
| .\photos\PH01236U.BMP | .BMP | BMP    | 216   | 143    | P    |
| .\photos\PH02039U.BMP | .BMP | BMP    | 216   | 143    | P    |
| .\photos\PH02752U.BMP | .BMP | BMP    | 216   | 142    | P    |
| .\photos\38467giu.gif | .gif | GIF    | 300   | 212    | P    |
| .\photos\AG00004_.GIF | .GIF | GIF    | 140   | 135    | P    |

Submit:

1) Your Python script

2) A screenshot of the successful execution and output
      
4) Submit
   A) Screenshot of the results in your IDE
   B) Your Script
'''

# Assignment 5 - Searching for Digital Images with Python
# Name: Wontae Kim
# Date: 2025-09-07


import os
from PIL import Image
from prettytable import PrettyTable

# 1) Ask user for a directory path
dir_path = input("Enter directory path: ")

# 2) Check if path is valid
if not os.path.isdir(dir_path):
    print("Invalid directory.")
    exit()

# 3) Create table for results
table = PrettyTable(["File", "Ext", "Format", "Width", "Height", "Mode"])

# 4) Go through each file in the directory
for file in os.listdir(dir_path):
    full_path = os.path.join(dir_path, file)
    if os.path.isfile(full_path):
        try:
            img = Image.open(full_path)  # Try to open image
            ext = os.path.splitext(file)[1]  # File extension
            fmt = img.format              # Image format
            w, h = img.size               # Width and Height
            mode = img.mode               # Image mode (RGB, L, P, etc.)
            table.add_row([file, ext, fmt, w, h, mode])
            img.close()
        except:
            # Skip if file is not an image
            continue

# 5) Print the table
print(table)
