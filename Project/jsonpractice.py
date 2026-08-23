import json

data = '{"naam": "Rohit", "age": 26}'

student = json.loads(data)

print(student["naam"])  
print(student["age"])