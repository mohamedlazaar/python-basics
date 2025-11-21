patient_name = input("what is your name ?")
patient_age = int(input('what is your age ?'))
is_new_patient = bool(input('are you a new patient'))

print(patient_name , ' has ', patient_age, ' new patient: ', is_new_patient)

# ======= if condition ========
temperature = float(input('enter the temperature'))

if temperature > 37:
    print("It's a hot day")
    print('Drink plenty of water')
else:
    print("its a cool day")

user_weight = float(input("Weight: "))
unit = input("(k) kg or (l) lbs: ")
l_default = 2.20462

if unit == 'l':
    print('Weight in Kg: ' , (user_weight * 1)/ l_default )
elif unit == 'k':
    print('Weight in Lbs: ', (user_weight * l_default) / 1)
else:
    print('wrong unit')

# ========= while =========
i=1
while i <= 5:
    # print(i)
    print(i * '*')
    i= i+1

# ======== Lists ========
names= ['john', 'bob', 'mosh', 'sam', 'mary']
names[3] = 'test'
names.insert(3,'hello')
names.append(2)
names.remove('hello')
print('john' in names)
print(len(names))
names.clear()
print(names)

# ======== loops ========
numbers = [1,2,3,4,5]

for number in numbers: 
    print(number)

i = 0
while i < len(numbers):
    print(numbers[i])
    i = i+1

# ========= Range() =======
numbers = range(0, 10, 2)
print(numbers)

for number in range(10):
    print(number)

# ========= tuples ======

numbers= (1,2,3)
print(numbers.count(2))