# Project Title
a price detector which selects products with abnormal prices based on z score

## Author's words
This project is to mainly demonstrate my capability of:
* designing and delivering clean and modular scripts
* implementing basic data processing and filtering anomalies
* structuring projects for easy maintenance and execution

## Description
This tool accepts a csv file as input. 
The file must be named as "productList" with .csv file extension and put under the path "/file/input/".
The file content must contain a header namely "ID,name,price". 
Data should be separated with comma, and different data should be in new line.
See sample under the path: "file/input/productList.csv".

After running this tool, a csv file listing products with abnormal prices will be produced under the path "/file/output/" and named as "abnormalProducts.csv".
Abnormal standard is defined by z score. Products with z score larger than 2.0 or less than -2.0 will be listed.
Sample can be viewed under: "file/output/abnormalProducts.csv".

## Getting Started
### Dependencies
Windows; python installed version equal to or later than 3.12.0.

### Installing
* download the project
* modify the name of your csv file to "productList.csv" and put under the path "file/input/"

### Executing program
open Windows command line (cmd), change directory to the "src" folder inside the project and run the project
```
cd (your directory)/PriceDetector/src
python main.py
```
## Authors
THL

## Version History
* 0.1
    * Initial Release