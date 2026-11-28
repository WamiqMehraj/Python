dict1={'name':'wamiq','age':20,'city':'srinagar'}
print(dict1['name'],type(dict1))


#all keys access
print(dict1.keys())

#all values access
print(dict1.values())

#items acess
print(dict1.items())

#05-11-2026

student_info={
    '1':'adil',
    '2':'tauseef'
}

student_info['3']='shahbaz'
print(student_info)




#to update
student_info.update({'1':'adil khan', '2':'tauseef ahmed'})

print(student_info)

#or

new_names={'4':'ikhlaaq','5':'ciyaan'}
student_info.update(new_names)
print(student_info)