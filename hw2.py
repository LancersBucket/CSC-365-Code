import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

COUNT = 50

data = pd.DataFrame({'Passed' : [np.random.choice(['Yes', 'No']) for _ in range(COUNT)],
                     'Study Hours' : [np.random.choice(['Low', 'Medium', 'High']) for _ in range(COUNT)],
                     'Attendance' : [np.random.choice(['Good', 'Poor']) for _ in range(COUNT)]
                    })

## 1. Display the dataset
print(data)

## 2. Total number of students
print("Total Students:",len(data))

## 3. P(Passed | Attendance = Good)
# P(Passed, Attendance = Good)
PAG = (data['Passed']=='Yes')&(data['Attendance']=='Good').sum()
# P(Attendance = Good)
AG = (data['Attendance']=='Good').sum()
print("P(Passed | Attendance = Good):", PAG/AG)

## 4. Display bar chart
passed_by_attendance = data[data['Passed']=='Yes']['Attendance'].value_counts().sort_index()
plt.bar(passed_by_attendance.index, passed_by_attendance.values)
plt.xlabel('Attendance')
plt.ylabel('Number of Students Who Passed')
plt.title('Number of Students Who Passed by Attendance')
plt.show()
