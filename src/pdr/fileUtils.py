import csv
import random

fieldnames = ["ID", "name", "price"]
outputFilePath = "../file/output/"

def mkTestFile():
    desiredLen = 4
    serialNum = 1
    with open("test_productList.csv", "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        while serialNum < 100:
            writer.writerow({fieldnames[0]: "SKU-" + str(serialNum).zfill(desiredLen),
                             fieldnames[1]: "product_" + str(serialNum),
                             fieldnames[2]: round(random.uniform(1000, 1500), 2)})
            serialNum += 1

def processFile(inputFilePath):
    """
    read csv file and return corresponding data list and prices
    """
    datalist = {}
    products = []
    prices = []
    with open(inputFilePath) as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # print(row)
            productId = str(row["ID"])
            name = str(row["name"])
            price = float(row["price"])
            products.append({fieldnames[0]: productId,
                             fieldnames[1]: name,
                             fieldnames[2]: price})
            prices.append(price)

    datalist.update({"products": products, "prices": prices})
    return datalist
    # print(products)
    # print(prices)

def writeFile(outputFilePath, dataList):
    """
    print datalist into csv
    """
    with open(outputFilePath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(dataList["highPrices"])
        writer.writerows(dataList["lowPrices"])
