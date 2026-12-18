#task 1
time_data = [
    (3.5, 2.0, 7.0), (5.0, 1.5, 6.5), (2.5, 3.0, 8.0),
    (4.0, 2.0, 6.0), (1.5, 4.5, 9.0), (3.0, 2.5, 7.5),
    (5.5, 1.0, 6.0), (2.0, 3.5, 8.5), (4.5, 2.0, 7.0),
    (3.0, 3.0, 7.5), (6.0, 1.5, 6.0), (2.5, 4.0, 8.0),
    (4.0, 2.5, 7.0), (5.0, 2.0, 6.5), (3.5, 2.5, 7.0)
]
low = []
moderate = []
high = []
for row in time_data:
    for hours in row:
        if hours < 3:
            low.append(hours)
        elif 3 <= hours <= 5:
            moderate.append(hours)
        else:
            high.append(hours)

print("Low Study Time:", low)
print("Moderate Study Time:", moderate)
print("High Study Time:", high)

#task2

low_days = len(low)
moderate_days = len(moderate)
high_days = len(high)

print("Number of days with low study time:", low_days)
print("Number of days with moderate study time:", moderate_days)
print("Number of days with high study time:", high_days)

#task3

study_minutes = []

for data in time_data:
    study = data[0]
    minutes = study * 60
    study_minutes.append(minutes)

print("Study time in minutes: ", study_minutes)

#task4

study_hour =[]
entertainment_hour = []
sleep_hour = []

for data in time_data:
    study = data[0]
    entertainment = data[1]
    sleep = data[2]

    study_hour.append(study)
    entertainment_hour.append(entertainment)
    sleep_hour.append(sleep)

avg_study = sum(study_hour) / len(study_hour)
avg_entertainment = sum(entertainment_hour) / len(entertainment_hour)
avg_sleep = sum(sleep_hour) / len(sleep_hour)

print(avg_study)
print(avg_entertainment)
print(avg_sleep)