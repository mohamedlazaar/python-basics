# ======== Data Sturctures ========
# Lists exp : my_list = [1, 2, 3, 4, 5]
my_list = [1, 2, 3, 4, 5]
# Tuples exp : my_tuple = (1, 2, 3, 4, 5)
my_tuple = (1, 2, 3, 4, 5)
# Sets exp : my_set = {1, 2, 3, 4, 5}
my_set = {1, 2, 3, 4, 5 }
# Dictionaries exp : my_dict = {'a': 1, 'b': 2, 'c': 3}
my_dict = {'a': 1, 'b': 2, 'c': 3}

# Manipulating Data Structures
# List operations
# indexing exp : my_list[0] = 1
first_element = my_list[0]
# slicing exp : my_list[1:4] = [2, 3, 4]
sub_list = my_list[1:4]
# appending exp : my_list.append(6)
my_list.append(6)
# removing exp : my_list.remove(3)
my_list.remove(3)

# Dictionary operations
#  get(key, default) exp : my_dict.get('a') = 1
value_a = my_dict.get('a')
# keys() exp : my_dict.keys() = dict_keys(['a', 'b', 'c'])
keys = my_dict.keys()
# values() exp : my_dict.values() = dict_values([1, 2, 3])
values = my_dict.values()
# items() exp : my_dict.items() = dict_items([('a', 1), ('b', 2), ('c', 3)])
items = my_dict.items()
# updating exp : my_dict['d'] = 4
my_dict['d'] = 4

# Set operations
#  union() exp : my_set.union({6, 7}) = {1, 2, 3, 4, 5, 6, 7}
union_set = my_set.union({6, 7})
# intersection() exp : my_set.intersection({4, 5, 6}) = {4, 5}
intersection_set = my_set.intersection({4, 5, 6})
# difference() exp : my_set.difference({4, 5}) = {1, 2, 3}
difference_set = my_set.difference({4, 5})
# adding exp : my_set.add(6)    
my_set.add(6)
# removing exp : my_set.remove(2)
my_set.remove(2)

# Exercice 1:
# Create a list to store names of your favorite fruits. Write code to access the second element and print it.
favorite_fruits = ["Apple", "Banana", "Cherry", "Date"]
print("Second favorite fruit", favorite_fruits[1])

# Exercice 2:
#  Define a dictionary to store information about your favorite book, including title, author, and genre. Use the method to retrieve the genre.
favorite_book = {
    "title": "Rich Dad Poor Dad",
    "author": "Robert Kiyosaki",
    "genre": "Personal Finance"
}
book_genre = favorite_book.get("genre")
print("Genre of favorite book:", book_genre)

# Exercice 3:
#  Write a program to generate a random set of numbers between 1 and ten. Use set operations to remove duplicates and display the unique numbers.
import random
random_numbers = [random.randint(1, 10) for _ in range(15)]
unique_numbers = set(random_numbers)    
print("Unique random numbers between 1 and 10:", unique_numbers)