# ---------------------------------------------
# Using the JSON Module
# ---------------------------------------------
# Serialization:
import json

# # sample python object
# data = {'name':'Alice', 'age':30, 'city':"new york"}

# # Serialize the object to a JSON string
# json_string = json.dumps(data)
# print("object to json sting", json_string)

# # write the JSON string to a file
# with open('data.json', 'w') as file:
#     json.dump(data, file)

# # ---------------------------------------------
# # Deserialization:
# # import json
# # Deserialize the JSON string back into a python object
# data = json.loads(json_string)
# print("data from json string", data)
# # Or read from a file and deserialize
# with open('data.json', 'r') as file:
#     data = json.load(file)

# print("data from json file", data)


# ---------------------------------------------
# Using the PICKLE Module
# ---------------------------------------------
# Serialization: (pickling)

# import  pickle

# # Sample Python object
# data = {'name':'Alice', 'age':30, 'city':"new york"}
# # Serialize the object to a file
# with open('data.pkl', 'wb') as file:
#     pickle.dump(data, file)

# # # ---------------------------------------------
# # # Deserialization: (unpickling)
# import pickle

# # Deserialize the object from the file
# with open('data.pkl', 'rb') as file:
#     loaded_data = pickle.load(file)
#     print(loaded_data)



# ---------------------------------------------
# Task
# ---------------------------------------------
def process_json(data: dict, filename: str) -> dict:
    with open(filename, 'w') as file:
        json.dump(data, file)
    with open(filename, 'r') as file:
        loaded_data = json.load(file)
    return loaded_data
