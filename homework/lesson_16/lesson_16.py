# Пункт 1 POST
import requests
pet_data = {
  "id": 322,
  "category": {
    "id": 1,
    "name": "Dogs"
  },
  "name": "Concrete",
  "photoUrls": [
    "string"
  ],
  "tags": [
    {
      "id": 1,
      "name": "Home"
    }
  ],
  "status": "available"
}
response = requests.post(
    "https://petstore.swagger.io/v2/pet",
    json=pet_data
)

print(response.status_code)
print(response.json())

# Пункт 2 GET
response = requests.get(
    "https://petstore.swagger.io/v2/pet/322"
)
print(response.status_code)
print(response.json())

# Пункт 3 PUT
updated_pet_data = {
  "id": 322,
  "category": {
    "id": 1,
    "name": "Dogs"
  },
  "name": "Conk rete",
  "photoUrls": [
    "string"
  ],
  "tags": [
    {
      "id": 1,
      "name": "Home"
    }
  ],
  "status": "available"
}
response = requests.put(
    "https://petstore.swagger.io/v2/pet",
    json=updated_pet_data
)
print(response.status_code)
print(response.json())

# Пункт 4 DELETE
response = requests.delete(
    "https://petstore.swagger.io/v2/pet/322"
)

print(response.status_code)
print(response.text)
