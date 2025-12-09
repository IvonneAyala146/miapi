# Documentación API Users

Este api permite una administración basica de usuarios que s almacenan en memoria usando la tecnologia de Python y Flask

### Metodos Soportados

- **GET**
- **POST**

### Ruta principal API

- **/v1/users**

### GET
> Este metodo lista todos los usuarios en el modelo de negocio
- **endpoint:** /v1/users
- **Http codes Response:**
    - 200 OK
    - 500 internal server error

- **JSON Schema Response:**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Generated schema for Root",
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "age": {
        "type": "number"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "age",
      "name"
    ]
  }
}
```
- **Example Response:**
```json
[
  {
    "age": 34,
    "name": "Ivonne"
  },
  {
    "age": 27,
    "name": "Lizeth"
  }
]
```

### POST
> Inserta un usuario en el modelo de negocio

- **endpoint:** /v1/users
- **Http codes Response:**
    - 201 Crearted
    - 400 
        - empty body
        - bad data type
        - incomplete body
    - 500 Internal server error

- **JSON Schema body:**

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Schema body API",
  "type": "object",
  "properties": {
    "name": {
      "type": "string"
    },
    "age": {
      "type": "number"
    }
  },
  "required": [
    "name",
    "age"
  ]
}
```

- **Example Body:**
```json
{
	"name":"Lizeth",
	"age":27
}
```