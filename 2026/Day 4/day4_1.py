with open("test_input.txt", "r") as file:
    barcodes = file.readlines()


def get_shortest_patten(barcode: str):
    for splitpoint in range(1,len(barcode), 1):
        pieces = [barcode[i:i+splitpoint].ljust(splitpoint, "?") for i in range(0,len(barcode), splitpoint)]
        if all(len(set(zeichen) - {'?'}) <= 1 for zeichen in zip(*pieces)):
            return splitpoint
    return len(barcode)


result = 0
for barcode in barcodes:
    
    result += get_shortest_patten(barcode.replace("\n",""))
print(result)