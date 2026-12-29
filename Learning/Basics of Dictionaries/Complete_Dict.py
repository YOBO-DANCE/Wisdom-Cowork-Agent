from random import randint

ID = {
    "id_no": 1,
    "name": "John Doe",
    "badge_no": randint(100, 500),
    "address": {
        "address_1": "Orange Street, New Mexico, Nevada, USA",
        "address_2": "New Orlando"
        }
}

ID["performance-report"] = 67, "out of", 100

print(ID["performance-report"]) # indexing

print(ID.get("performance-report")) # method

ID.pop("id_no")
print(ID)