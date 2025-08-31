# Traffic Impact on Green Taxi Fares in New York City

## Overview
This project analyses the relationship between **traffic congestion** and **green taxi fares** in New York City.  
Green taxis, introduced in 2013 to serve the outer boroughs, face operational restrictions compared to yellow taxis, including limitations on pickups in key areas like airports and central Manhattan.  

By combining **NYC Taxi & Limousine Commission trip records** with **NYC Department of Transportation traffic volume data**, this study uncovers how congestion influences driver earnings and proposes data-driven strategies for optimising operations.

---

## Objectives
- Quantify the impact of traffic volume on trip fares.
- Compare fare trends across boroughs, times of day, and days of the week.
- Build regression models to predict fares under varying traffic conditions.
- Identify strategies for improving driver revenue through optimal time and location targeting.

---

## Data Sources
- **[NYC TLC Green Taxi Trip Records](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)**  
  *(January 2022 – May 2023)*
- **[NYC DOT Automated Traffic Volume Counts](https://data.cityofnewyork.us/Transportation/Automated-Traffic-Volume-Counts/7ym2-wayt)**

---

## Methodology
1. **Data Cleaning & Preprocessing**  
   - Removed incomplete and invalid trip records  
   - Standardised timestamps and location IDs  
   - Merged trip data with hourly traffic volume data  

2. **Feature Engineering**  
   - Temporal: hour of day, day of week, month, weekend/holiday flag  
   - Traffic metrics: log of traffic volume, peak/off-peak indicator  

3. **Analysis & Modelling**  
   - Exploratory data analysis (EDA) to identify patterns  
   - Linear regression to measure the relationship between traffic and fares  
   - Effect size estimation across boroughs and time windows  

4. **Insights & Recommendations**  
   - Suggested optimal shifts and boroughs for higher revenue  
   - Indicated potential benefit of dynamic pricing during low-traffic periods  

---

## Key Findings
- Fares per trip are **higher** in low-congestion times, especially in certain boroughs.
- High congestion reduces trip turnover, lowering total earnings despite traffic-induced fare gains.
- Targeting **low-traffic peak fare windows** can increase driver income.
- Dynamic pricing strategies could better align fare rates with real-time demand and traffic levels.

---

## Project Structure
.
├── data/                  # Raw and processed datasets
├── notebooks/             # Jupyter notebooks for EDA and modelling
├── scripts/               # Python scripts for data processing & modelling
├── plots/                 # Data visualisation
├── report/                # Visualisations used for report
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation

---

## How to Run
1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/green-taxi-traffic-impact.git
   cd green-taxi-traffic-impact
2. **Install the required dependencies**
   ```bash
   pip install -r requirements.txt
3. `1_download_data.ipynb`: This downloads the raw taxi data into the `data/landing` directory.
4. `2_taxi_transformations.ipynb`: This notebook details basic transformation steps to preprocess the taxi data and outputs it to the `data/raw` directory.
5. Download the traffic data from this link: https://data.cityofnewyork.us/Transportation/Automated-Traffic-Volume-Counts/7ym2-wayt/about_data. Download the dataset in CSV form then put it into your project directory in the `data/landing` directory. (Make sure that when the CSV is loaded in the notebook, the file name is changed to fit the new file that is downloaded)
6. Download the Taxi Zone Lookup Table and Taxi Zone Shapefile from this link: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page. The shapefile will be in a zip form. Extract it and put it into the `data` directory. This will create `data/taxi_zones`. Afterwards, put the `taxi_zone_lookup.csv` into the folder as well.
7. `3_traffic_transformations.ipynb`: This notebook details basic transformation steps to preprocess the traffic data and outputs it to the `data/raw` directory.
8. `count_data.py` and `4_taxi_preprocessing.ipynb`: The script was used with the notebook details to preprocess and conduct preliminary analysis on the taxi data and outputs it to the `data/curated` directory.
9. `5_traffic_preprocessing.ipynb`: This notebook details steps to preprocess and conduct preliminary analysis on the traffic data.
10. `6_join_and_preprocessing.ipynb`: This notebook details how the traffic and taxi datasets were joined together along with more analysis and the data is saved to the `data/curated` directory.
`data/curated`
11. `7_analysis.ipynb`: This notebook contains the geospatial visualisation analysis and the images are saved under `plots`.
12. `evaluation.py`, `train_and_evaluate.py`, `random_forest.py`, and `8_modelling.ipynb`: The scripts are used within the notebook to run the different machine learning models and perform evaluations on them, then the graphs are saved under `plots`.

Troubleshooting:
Due to the nature of WSL, sometimes the code can break while running. If any issues happen, try to close other apps and other notebooks to open up more storage for the program. Also restart the notebook and re-run everything from the beginning as this often fixes these kinds of issues. If any issues persist, try and restart WSL. Make sure that all directories are accurate as there can be some changes when downloading the files.


