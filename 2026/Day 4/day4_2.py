from day4_1 import get_shortest_patten
with open("day4_input.txt", "r") as file:
    barcodes = file.readlines()
long_barcode = ""
for line in barcodes:
    long_barcode = long_barcode + line.replace("\n","")

get_shortest_patten(long_barcode)
