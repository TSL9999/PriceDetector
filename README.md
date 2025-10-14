## Project Title
Price Anomaly Detector

## Description
This tool detects and filters products with abnormal prices. An anomaly is defined as a record whose absolute z score of price is greater than 2.

### Input
This tool accepts a csv file named "productList", located in "file/input/".

**Requirements:**
- File name: `productList.csv`
- Header: `ID,name,price`
- Data Format: comma-separated, one product per line

**Example:**
`file/input/productList.csv`

### Output
After running this program, a csv file listing all products with abnormal prices will be generated in `/file/output/` with the name `abnormalProducts.csv`.

**Example:**
`file/output/abnormalProducts.csv`

## Getting Started
### Dependencies
- Python version >= 3.12.0.
- pipenv (for virtual environment and dependency management)

### Installing
* Download the project
* Use pipenv to install necessary packages

### Executing program
open a terminal (Windows cmd or Powershell), change directory to the `src/pdr` and run:
```
cd your directory/PriceDetector/src/pdr
python main.py
```
## Authors
THL

## Version History
* 0.1
    * Initial Release