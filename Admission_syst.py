print('<<<<<<<<<<<<<<<<<<<<<<<< Welcome to ILs Mini admission portal >>>>>>>>>>>>>>>>>>>>')
print()
dict1={
    'data science':{},
    'cloud computing':{},
    'cybersecurity':{}
}
print("Courses available: 1. data Science 2. cloud Computing 3. cybersecurity")
print()
name=input("please enter your name: ")
course_selected=input("please select the course you are interested in: ")

qual=input("Please enter your highest qualification: ")
age=input("please enter your age: ")
subs=input("please enter your subjects in higher secondary: ")
email_id=input("please enter your email id: ")
phone_number=input("Please enter your phone number: ")

dict1[course_selected][name]=[f'''
Qualification: {qual};
Age: {age};
stream: {subs}:
Email id: {email_id};
Phone number: {phone_number}
''']

print('Thankyou for regestering with ILS ,you will be contacted soon for further process')

print(dict1)
