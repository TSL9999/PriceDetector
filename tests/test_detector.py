from src.pdr import detector

def test_filterData():
    data = {"products" : [
                { "ID" : "SKU-0001", "name" : "product_1", "price" : 521},
                { "ID" : "SKU-0002", "name" : "product_2", "price" : 487},
                { "ID" : "SKU-0003", "name" : "product_3", "price" : 605},
                { "ID" : "SKU-0004", "name" : "product_4", "price" : 478},
                { "ID" : "SKU-0005", "name" : "product_5", "price" : 512},
                {"ID" : "SKU-0006", "name" : "product_6", "price" : 531},
                {"ID" : "SKU-0007", "name" : "product_7", "price" : 499},
                {"ID" : "SKU-0008", "name" : "product_8", "price" : 1203},
                {"ID" : "SKU-0009", "name" : "product_9", "price" : 538},
                {"ID" : "SKU-0010", "name" : "product_10", "price" : 508}
    ],
            "prices" : [521, 487, 605, 478, 512, 531, 499, 1203, 538, 508]
            }

    abnormalProducts = detector.filterData(data)
    assert len(abnormalProducts["highPrices"]) == 1
    assert abnormalProducts["highPrices"][0]["ID"] == "SKU-0008"