yoe=int(input('How many years of experience do you have: '))
python=input('Do you know how to code in python(enter yes or no): ')
project=int(input('How many projects have you made: '))
comm_skill=input('Do you have communication skills(enter yes or no): ')

  

if yoe>5 and yoe<9 or python=="yes" or comm_skill=="yes" or project>=5:
    print('Congratulation, You are eligible for the job')
else:
    print('Unfortunately ,you are not eligible for the job')
        

        