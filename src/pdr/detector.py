import statistics


def filterData(datalist):
    """
    filter prices based on z score. This func will return data with z score > 2 or < -2
    """
    meanNum = statistics.mean(datalist["prices"])
    sdNum = statistics.stdev(datalist["prices"])
    '''
    print("datalist['prices']", datalist["prices"])
    print("mean:", meanNum)
    print("stdev:", sdNum)
    '''
    abnormalProducts = {}
    highPrices = []
    lowPrices = []

    for product in datalist["products"]:
        zScore = (product["price"] - meanNum) / sdNum
        print(product["ID"] + ", zScore:" + str(zScore))
        if zScore > 2:
            highPrices.append(product)
        if zScore < -2:
            lowPrices.append(product)

    abnormalProducts.update({"highPrices": highPrices, "lowPrices": lowPrices})
    # print(abnormalProducts)
    return abnormalProducts
