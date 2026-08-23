# Java script object notation module or JSON 

import json 

student = {
           "name": "Rohit",
           "age": 26,
           "City": "Surat"
}
data = json.dumps(student)

print(data)