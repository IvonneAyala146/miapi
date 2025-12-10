from flask import Flask, jsonify, request
from model import *
import logging #Uso de bitacoras en Python 

app = Flask(__name__)


#Configuración basica bitácora

#Crear nuevo archivo api.log y añade las nuevas entradas al final del archivo
logging.basicConfig(filename="api.log", filemode="a", level=logging.INFO)

#Crear el logger (permite el registro en la bitácora)
LOGGER = logging.getLogger(__name__)


#-.-.-.-. Bearer Token implementation -.-.-.-. 
TOKEN = "0123456789AEIOU" #rotar cada cierto tipo

def check_token():
    auth = request.headers.get("Authorization")

    #validar que exista el header
    if not auth:
        return False
    
    #validar formato debe de ser "Bearer <token>"
    parts = auth.split()  # Separo Bearer y el token

    #el tamaño debe ser de 2 y debe de comenzar con la palabraBarer
    if len(parts)!=2 and parts[0]!="Bearer":
        return False
    
    #validamos el token del header on el toen registrado en el api
    return parts[1]==TOKEN

#-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.

#ruta all users GET http://ip:port/v1/users
@app.get("/v1/users")
def get_users():
    #convertir usuarios a Json
    user_json=[{"name":t.name, "age": t.age} for t in get_data()]
    LOGGER.info("OPERATION OK: Método GET users ejecutado correctamente")
    return jsonify(user_json),200

#ruta insert user POST  http://ip:port/v1/users
@app.post("/v1/users")
def insert_user():
    #-.-.-.-.-.secure endpoint-.-.-.-.-.
    if not check_token():
        LOGGER.warning("AUTH NOT SUCCESS: Bearer token incorrecto")
        return jsonify({"message":"No autorizado"}), 401

    get_body=request.get_json()
    
    if get_body: #Existe el cuerpo?
        name=get_body.get("name")
        age=get_body.get("age")
        
        if name and age:  #nombre y edad Existen?
            if str(name).isalpha() and str(age).isdigit():
                user=User()
                user.age=int(age)
                user.name=str(name)
                insert_in_memory(user)
                LOGGER.info(f"INSERT SUCCESS: {name}, {age}")
                return jsonify({"messsage":"ok"}), 201  #creado
            else:
                LOGGER.warning(f"VALUE ERROR: {name} o {age} son invalidos")
                return jsonify({"messsage":"Tipo de dato invalido"}), 400

        else:
            LOGGER.warning("BODY INCOMPLETO: Faltan argumentos en el cuerpo del request")
            return jsonify({"messsage":"Falta name o age en body"}), 400
    
    else: #si no Existe el cuerpo?
        return jsonify({"messsage":"Falta body"}),400


#Iniciar APi
if __name__ =="__main__":
    app.run(debug=True, port=8080)


