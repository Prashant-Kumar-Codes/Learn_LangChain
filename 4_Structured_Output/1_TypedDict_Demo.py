from typing import TypedDict
 
class Person(TypedDict):
    name: str
    age: int
    
    
per1: Person = {'name': 'Prashant Kumar', 'age':19}
per2: Person = {'name': 'Prashant Kumar', 'age':'19'}

print(per1)
print(per2)