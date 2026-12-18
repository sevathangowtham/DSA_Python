# 1. Accessing dictionary values
student = {
    'name': 'Gowtham',
    'age': 21,
    'course': 'Data Science'
}

print(student['name'])
print(student['age'])
print(student['course'])

#Adding new wlement

student['city'] = 'Bengaluru'
print(student['city'])

# 3. Updating existing values
student['age'] = 30
print(student['age'])

#4. Removing elements
#use del to remove the element

del student['city']
print(student)

#Q1. Create a dictionary containing your name, age, and course. Print each value separately.

student = {'Name' : 'David',
           'Age' : 29,
           'Course': 'Artist'}
print('Name is :', student['Name'])
print('age is :', student['Age'])
print('Course is :', student['Course'])

#Q2. Add an element called city to your dictionary.
student['City'] = 'Mumbai'

print(student)

#Q3. Update the age in your dictionary.

student['Age'] = 35
print('updated age is :',student['Age'])

#Q4. Delete the course key from your dictionary.

del student['Course']

#Q5. Create this dictionary and calculate the total marks using a loop.

marks = {
    'Maths': 85,
    'Python': 90,
    'Science': 80,
    'English': 75
}
count = 0

for sub , mark in marks.items():
    count +=mark
print('total mark', count)

# Practice – Level 2

#Q1. Count the number of students who scored above 80.
marks = {
    'David': 85,
    'Rahul': 65,
    'Ben': 90,
    'John': 75,
    'Max': 95
}
count = 0
for val in marks.values():
    if val > 80:
        count += 1
print(f'{count} student aboue 80')

#Q2. Find the highest-scoring student.

high_sore = float("-inf")

for max_val in student.values():
    num_val = float(val)
    if num_val > high_sore:
        high_sore = num_val
print('highist score is :', high_sore)

# Q3. Calculate the average marks.

total_mark = 0
avg = 0.0
for avg_score in marks.values():
    #avg_float = float(avg_score)
    total_mark += avg_score
    avg_val = total_mark / len(marks)
    avg = avg_val

print('Avg of total mork',avg )

# Q4. Create a new dictionary containing only students who scored 80 or above.

new_marks = {}

for key, mark1 in marks.items():

    if mark1 >= 80:
        new_marks[key] = mark1

print(new_marks)