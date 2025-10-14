import detector as detector
import fileUtils as fileUtils

if __name__ == '__main__':
    print("### script start ####")
    # mkTestFile()

    fileToRead = "../../file/input/productList.csv"
    outputFile = "../../file/output/abnormalProducts.csv"

    data = fileUtils.processFile(fileToRead)
    filteredData = detector.filterData(data)
    fileUtils.writeFile(outputFile, filteredData)
    print("### complete ####")
