import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="darkgrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print("Data Loaded Successfully")
        return df
    except Exception as e:
        print("Error loading file:", e)
        return None

def transform_data(df):
    print("Transforming Data...")

    df = df.drop(['Province/State', 'Lat', 'Long'], axis=1, errors='ignore')
    df = df.groupby('Country/Region').sum()
    df = df.transpose()
    df.index = pd.to_datetime(df.index)
    df.reset_index(inplace=True)
    df.rename(columns={'index': 'date'}, inplace=True)

    print("Data Transformed")
    return df

def explore_data(df):
    print("Dataset Info:")
    print(df.info())

    print("First 5 Rows:")
    print(df.head())

def add_analysis(df, country):
    if country in df.columns:
        cases = df[country]
        deaths = cases.diff().fillna(0)

        df['daily_cases'] = np.where(cases > 0, cases.diff().fillna(0), 0)
        df['growth_rate'] = np.where(cases > 0,
                                     (cases.diff().fillna(0) / cases) * 100,
                                     0)

        print("Analysis columns added")

    return df

def get_country_data(df, country):
    if country in df.columns:
        return df[['date', country]]
    else:
        print("Country not found")
        return None

def plot_matplotlib(df, country):
    print("Generating Matplotlib Graph...")

    plt.plot(df['date'], df[country], label='Total Cases')

    plt.title(f"COVID-19 Total Cases - {country}")
    plt.xlabel("Date")
    plt.ylabel("Cases")
    plt.legend()
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

def plot_seaborn(df, country):
    print("Generating Seaborn Graph...")

    sns.lineplot(x=df['date'], y=df[country])

    plt.title(f"COVID-19 Trend (Seaborn) - {country}")
    plt.xticks(rotation=45)
    plt.show()

def save_plot(df, country):
    filename = f"covid_plot_{country}.png"

    plt.plot(df['date'], df[country])
    plt.title(f"Saved Plot - {country}")
    plt.xticks(rotation=45)

    plt.savefig(filename)
    plt.clf()

    print(f"Plot saved as {filename}")

def main():
    df = None

    while True:
        print("""
==============================
COVID-19 Data Analysis Program
==============================
1. Load Dataset
2. Transform Data
3. Explore Data
4. Add Analysis
5. Select Country
6. Matplotlib Visualization
7. Seaborn Visualization
8. Save Plot
9. Exit
""")

        choice = input("Enter your choice: ")

        if choice == '1':
            path = input("Enter confirmed cases CSV file path: ")
            df = load_data(path)

        elif choice == '2':
            if df is not None:
                df = transform_data(df)
            else:
                print("Load data first")

        elif choice == '3':
            if df is not None:
                explore_data(df)
            else:
                print("Load data first")

        elif choice == '4':
            if df is not None:
                country = input("Enter country name: ")
                df = add_analysis(df, country)
            else:
                print("Load data first")

        elif choice == '5':
            if df is not None:
                country = input("Enter country name: ")
                country_df = get_country_data(df, country)
                if country_df is not None:
                    print(country_df.tail())
            else:
                print("Load data first")

        elif choice == '6':
            if df is not None:
                country = input("Enter country name: ")
                plot_matplotlib(df, country)
            else:
                print("Load data first")

        elif choice == '7':
            if df is not None:
                country = input("Enter country name: ")
                plot_seaborn(df, country)
            else:
                print("Load data first")

        elif choice == '8':
            if df is not None:
                country = input("Enter country name: ")
                save_plot(df, country)
            else:
                print("Load data first")

        elif choice == '9':
            print("Exiting Program")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()