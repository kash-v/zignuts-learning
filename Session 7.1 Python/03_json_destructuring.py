import json

data = '''
{
    "name": "Rahul",
    "age": 22,
    "skills": ["Python", "Django", "SQL"],
    "address": {
        "city": "Ahmedabad",
        "state": "Gujarat"
    },
    "projects": [
        {
            "title": "Inventory System",
            "technology": "Python"
        },
        {
            "title": "Portfolio",
            "technology": "HTML"
        }
    ]
}
'''

student = json.loads(data)

name = student["name"]
age = student["age"]

skills = student["skills"]

city = student["address"]["city"]
state = student["address"]["state"]

first_project = student["projects"][0]
second_project = student["projects"][1]

print("Name:", name)
print("Age:", age)

print("Skills:")
for skill in skills:
    print(skill)

print("City:", city)
print("State:", state)

print("Projects:")
print(first_project["title"], "-", first_project["technology"])
print(second_project["title"], "-", second_project["technology"])