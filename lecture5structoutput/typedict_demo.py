from typing import TypedDict
class Person(TypedDict):
  name: str
  age: int
new_person: Person={'name':'Anchal','age':19}
#Agr typedict me hum int ko string me bhi likhe dict ke andar to koi error nhi aayega jaise ki yaha age int me h par hum string me pass kar diye h koi dikkat nhi h
new_person2: Person={'name':'Radha','age':'56'}
print(new_person)
print(new_person2)