from flask import Blueprint,request,jsonify
from config.db import get_db_connection

# Crear el blueprint
tareas_bp = Blueprint('tareas',__name__)
#Crear un endpoint obtener tareas
@tareas_bp.route('/obtener',methods=['GET'])
def get():
    return jsonify({"mensaje":"Estas son tus tareas"})

#Crear endpoiont con post recibiendo datos desde el body.
@tareas_bp.route('/crear', methods = ['POST'])
def crear():
    #Obtener los datos del body
    data=request.get_json()
    #nombre = data.get('nombre')
    #apellido=data.get('apellido')
    descripcion = request.get_json('descripcion')
    if not descripcion:
        return jsonify({"error":"Debes teclear una descripción"}),400
    
    #Obtenemos el cursos
    cursor=get_db_connection()

    #Hacemos el insert
    try:   
        cursor.execute('INSERT INTO tareas(descripcion) values (%s)',(descripcion,))
        cursor.connection.commit()
        return jsonify({"message":"Tarea creada"}),201
    except Exception as e:
        return jsonify({"Error":f"No se pudo crear la tarea: {str(e)}"})
    finally:
        #Cierro el cursos y la conexion  
        cursor.close()


#Crear endpoint usando PUT y pasando datos por el body y el url
@tareas_bp.route('/modificar/<int:user_id>',methods=['PUT'])
def modificar(user_id):
    data=request.get_json()
    nombre = data.get('nombre')
    apellido=data.get('apellido')
    mensaje= f"Usuario id: {user_id} y nombre {nombre}, hola"
    return jsonify({"Saludo":mensaje})