#BSIT 2A
#CRUZ, Alden Euan Raine B.
#FERNANDEZ, Gideon P.

# tuple for subjects
subjects = ('ADET','NET1','PYTHON','WEBDEV','GAMEDEV','SOCSCI103','SOCSCI102','RIZAL','PE')

#list for grades
grades = []

#loop for input 
for subject in subjects:
    while True:
        grade = float(input(f'Input grade for {subject}: '))

        #check if the inputted number is valid
        if 0 <= grade and grade <= 100:
            grades.append(grade)
            break  #exit if valid if invalid move to else and repeat
        else:
            print(f'Invalid input')

# compute average
total = sum(grades)
average = total / len(grades)

# loop to display grades by index
print('\nStudent Grades')
for i in range(len(subjects)):
    print(f'{subjects[i]} = {grades[i]}')

# display average
print(f'Average:', average)

#if passed will printout passed
if average >= 75:
    print(f'Passed')

#likewise with failed
else:
    print(f'Failed')