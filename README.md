[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/Yi0Zbe2y)
# MAST30034 Project 1 README.md
- Name: `Robertus Jonathan Indradjaja`
- Student ID: `1278736`

**Research Goal:** Analyse Traffic Impact on Green Taxi Fares in NYC

**Requirements:** Make sure all requirements are downloaded first before running the code, they can be found under `requirements.txt`

**Timeline:** The timeline for the research area is January 2022 - May 2023.

To run the pipeline, please visit the `notebooks` directory and run the files in order:
1. `1_download_data.ipynb`: This downloads the raw taxi data into the `data/landing` directory.
2. `2_taxi_transformations.ipynb`: This notebook details basic transformation steps to preprocess the taxi data and outputs it to the `data/raw` directory.
3. Download the traffic data from this link: https://data.cityofnewyork.us/Transportation/Automated-Traffic-Volume-Counts/7ym2-wayt/about_data. Download the dataset in CSV form then put it into your project directory in the `data/landing` directory. (Make sure that when the CSV is loaded in the notebook, the file name is changed to fit the new file that is downloaded)
4. Download the Taxi Zone Lookup Table and Taxi Zone Shapefile from this link: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page. The shapefile will be in a zip form. Extract it and put it into the `data` directory. This will create `data/taxi_zones`. Afterwards, put the `taxi_zone_lookup.csv` into the folder as well.
5. `3_traffic_transformations.ipynb`: This notebook details basic transformation steps to preprocess the traffic data and outputs it to the `data/raw` directory.
6. `count_data.py` and `4_taxi_preprocessing.ipynb`: The script was used with the notebook details to preprocess and conduct preliminary analysis on the taxi data and outputs it to the `data/curated` directory.
7. `5_traffic_preprocessing.ipynb`: This notebook details steps to preprocess and conduct preliminary analysis on the traffic data.
8. `6_join_and_preprocessing.ipynb`: This notebook details how the traffic and taxi datasets were joined together along with more analysis and the data is saved to the `data/curated` directory.
`data/curated`
9. `7_analysis.ipynb`: This notebook contains the geospatial visualisation analysis and the images are saved under `plots`.
10. `evaluation.py`, `train_and_evaluate.py`, `random_forest.py`, and `8_modelling.ipynb`: The scripts are used within the notebook to run the different machine learning models and perform evaluations on them, then the graphs are saved under `plots`.

Troubleshooting:
Due to the nature of WSL, sometimes the code can break while running. If any issues happen, try to close other apps and other notebooks to open up more storage for the program. Also restart the notebook and re-run everything from the beginning as this often fixes these kinds of issues. If any issues persist, try and restart WSL. Make sure that all directories are accurate as there can be some changes when downloading the files.


