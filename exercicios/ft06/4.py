nums=[10, 2.5, 7, 11, 7.9, "Python", True,6, 5.8 , "Listas"]

#count the number of integers, floats, strings and booleans in the list
int_num = 0
float_num = 0
str_num = 0
bool_num = 0

for i in nums:
    if type(i) == int:
        int_num += 1
    elif type(i) == float:
        float_num += 1
    elif type(i) == str:
        str_num += 1
    else:
        bool_num += 1

print("Number of integers: ", int_num)
print("Number of floats: ", float_num)
print("Number of strings: ", str_num)
print("Number of booleans: ", bool_num)

#compute the average of all integers in the list
integers = []
for i in nums:
    if type(i) == int:
        integers.append(i)
print("The average of all integers: ", sum(integers)/len(integers))
print(integers)
