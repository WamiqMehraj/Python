#packs of paper
packs=15
sheets_per_pack=40
used_sheets=125
remaining_sheets=packs*sheets_per_pack-used_sheets
print("remaining sheets:",remaining_sheets)

#area of square
side=13
area=side*side
print("area of square is ", area)
print("is the area greater than 160?", area>160)

#sweets leftover
total_sweets=203
sweets_per_jar=15 
print("total number of jars used are",203//15 ,"and sweets left over:",203%15)


#family expenses
budget=9000
food=2750
bills=1800
travel=1250
remaining  =budget-food-bills-travel
print("remaining amount after expenses is",remaining  ,"and is it less than 3500?",remaining<3500)


#comparing powers
num1=3**5
num2=5**3
print("the result of 3**5 is ",num1," and the result of 5**3 is ",num2," is 3**5 greater than 5**3?",num1>num2)