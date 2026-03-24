# COVID-19 Data Analysis & Visualization

## Project Overview

This project analyzes COVID-19 data using the Johns Hopkins University dataset. It focuses on understanding the spread of the virus by examining trends in confirmed cases over time for different countries. The project also performs data transformation and applies analytical techniques using NumPy.

## Objectives

* Load and process real-world COVID-19 dataset
* Transform raw data into time-series format
* Analyze country-wise COVID-19 trends
* Calculate daily cases and growth rate
* Visualize data using Matplotlib and Seaborn

## Dataset

Source: Johns Hopkins University COVID-19 Dataset
File Used: `time_series_covid19_confirmed_global.csv`

## Technologies Used

* Python
* Pandas (Data manipulation)
* NumPy (Numerical analysis)
* Matplotlib (Data visualization)
* Seaborn (Advanced visualization)

## Features

* Menu-driven program for user interaction
* Data loading with error handling
* Data transformation (wide to time-series format)
* Country-wise filtering
* Daily cases calculation
* Growth rate analysis
* Graph visualization using Matplotlib and Seaborn
* Save plots as image files

## Project Structure

```
COVID-19-Analysis/
│
├── main.py
├── dataset/
│   └── time_series_covid19_confirmed_global.csv
└── README.md
```

## How to Run

1. Install required libraries:

```
pip install pandas numpy matplotlib seaborn
```

2. Download dataset and place it in project folder

3. Run the program:

```
python main.py
```

4. Follow the menu options to perform analysis

## Sample Functionalities

* Load dataset
* Transform dataset into usable format
* View dataset summary
* Select country for analysis
* Generate graphs of COVID-19 trends
* Save visualizations

## Output

* Line graphs showing COVID-19 case trends
* Analytical columns like daily cases and growth rate
* Saved plot images

## Conclusion

This project demonstrates how Python can be used for real-world data analysis and visualization. It highlights the importance of data transformation and provides insights into COVID-19 trends across different countries.

## Future Enhancements

* Add death and recovery datasets
* Multi-country comparison
* GUI-based interface
* Advanced statistical analysis

## Author

Your Name

## License

This project is for academic purposes only.
