import pandas as pd

def calculate_demographic_data(file_path='adult.data.csv'):
    # Read CSV file
    df = pd.read_csv(file_path)

    # 1. How many people of each race are represented in this dataset?
    race_count = df['race'].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    total_people = df.shape[0]
    num_bachelors = df[df['education'] == 'Bachelors'].shape[0]
    percentage_bachelors = round((num_bachelors / total_people) * 100, 1)

    # 4. Percentage of people with advanced education (Bachelors, Masters, Doctorate) making >50K
    advanced_education = ['Bachelors', 'Masters', 'Doctorate']
    higher_edu = df[df['education'].isin(advanced_education)]
    higher_edu_rich = higher_edu[higher_edu['salary'] == '>50K']
    percentage_higher_edu_rich = round((higher_edu_rich.shape[0] / higher_edu.shape[0]) * 100, 1)

    # 5. Percentage of people without advanced education making >50K
    lower_edu = df[~df['education'].isin(advanced_education)]
    lower_edu_rich = lower_edu[lower_edu['salary'] == '>50K']
    percentage_lower_edu_rich = round((lower_edu_rich.shape[0] / lower_edu.shape[0]) * 100, 1)

    # 6. Minimum number of hours worked per week
    min_work_hours = df['hours-per-week'].min()

    # 7. Percentage of people who work minimum hours and earn >50K
    min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_min_workers = min_workers[min_workers['salary'] == '>50K']
    rich_percentage_min_workers = round((rich_min_workers.shape[0] / min_workers.shape[0]) * 100, 1)

    # 8. Country with highest percentage of people earning >50K
    countries = df['native-country'].value_counts()
    rich_countries = df[df['salary'] == '>50K']['native-country'].value_counts()
    highest_earning_country = (rich_countries / countries * 100).idxmax()
    highest_earning_country_percentage = round((rich_countries / countries * 100).max(), 1)

    # 9. Most popular occupation for those who earn >50K in India
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    # Return all results in a dictionary
    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'percentage_higher_edu_rich': percentage_higher_edu_rich,
        'percentage_lower_edu_rich': percentage_lower_edu_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage_min_workers': rich_percentage_min_workers,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
