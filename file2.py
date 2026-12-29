# csv file

import csv
import io

# Create a CSV sample in memory
csv_data = """Year,Industry,Value
2014,Manufacturing,769400
2014,Manufacturing,48000
2014,Manufacturing,12
"""

csvFile = io.StringIO(csv_data)
csvReader = csv.reader(csvFile)

for row in csvReader:
    print(row)