import pandas as pd


df=pd.DataFrame()
df=pd.read_csv("df_task.csv")

#count of races
count_race=pd.Series(data=df["race"].value_counts())
print(count_race)

#mean age of men
average_men=df.loc[df["sex"]=="Male","age"]
average_men=average_men.mean()
print("Average age of men: ", average_men)

#Bachelor's degree
bachelors=df[df["education"]=="Bachelors"].shape[0]/df.shape[0]*100
print("Percentage of people with Bachelor's degree: ", bachelors, "%")

#percentage of advanced education >=50k
adv_edu=df[(df["education"].isin(["Bachelors", "Masters", "Doctorate"])) & (df["salary"] == ">=50K")].shape[0]/df.shape[0]*100
print("Percentage of people of advanced education and salary >=50k: ", adv_edu, "%")

#percentage of basic education >=50k
non_adv_edu=df[(~df["education"].isin(["Bachelors", "Masters", "Doctorate"])) & (df["salary"] == ">=50K")].shape[0]/df.shape[0]*100
print("Percentage of people without advanced education and salary >=50k: ", non_adv_edu, "%")

#min hours per week
min_hours=df["hours-per-week"].min()
print("Minimum number of hours a person works per week: ",min_hours)

#min hours per week >=50k
min_hours_salary=df[(df["hours-per-week"]==min_hours) & (df["salary"]== ">=50K")].shape[0]/df[df["hours-per-week"]==min_hours].shape[0]*100
print("Minimum number of hours a person works per week with salary >=50k: ",min_hours_salary,"%")

#country >=50k
country_stats = df.groupby('native-country').agg(
    total=('salary', 'count'),
    high_earners=('salary', lambda x: (x == '>50K').sum())
).reset_index()
country_stats['percentage'] = (country_stats['high_earners'] / country_stats['total']) * 100
max_idx = country_stats['percentage'].idxmax()
top_country = country_stats.loc[max_idx]
print(f"Country with highest percentage earning >50K: {top_country['native-country']}")
print(f"Percentage: {top_country['percentage']}%")

#India occupations

india_high_earners = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
occupation_counts = india_high_earners['occupation'].value_counts()
print(f"\nMost popular occupation: {occupation_counts.index[0]}")
