student_details = []
def add_student():
    student = {}
    student['Student Name'] =  input('Student_name:')
    student['ID'] = int(input('Student_ID:'))
    student['Class'] = input('Enter Education Stream:')
    student['Phone'] = int(input('Enter phone No:'))
    student_details.append(student)
    print('Details Added Successfully....')

def view_student():
    print(student_details)

while True:
    user_input = int(input('''press 1 to add student details: \npress 2 to view student details: \npress 3 to exit '''))
    if user_input == 1:
        add_student()
    elif user_input==2:
        view_student()
    elif user_input == 3:
        break    
     
print(student_details)