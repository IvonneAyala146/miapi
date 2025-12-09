from flask import Flask, jsonify, request
from model import *

app = Flask(__name__)

#ruta all users GET http://ip:port/v1/users
@app.get("/v1/users")
def get_users():
    #convertir usuarios a Json
    user_json=[{"name":t.name, "age": t.age} for t in get_data()]
    return jsonify(user_json),200

#ruta insert user POST  http://ip:port/v1/users
@app.post("/v1/users")
def insert_user():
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

                return jsonify({"messsage":"ok"}), 201  #creado
            else:
                return jsonify({"messsage":"Tipo de dato invalido"}), 400

        else:
            return jsonify({"messsage":"Falta name o age en body"}), 400
    
    else: #si no Existe el cuerpo?
        return jsonify({"messsage":"Falta body"}),400


#Iniciar APi
if __name__ =="__main__":
    app.run(debug=True, port=8080)


