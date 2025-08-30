from flask import Flask, request, jsonify

app = Flask(__name__)

# Base de datos ficticia usando una lista de diccionarios
libros = [
    {"id": 1, "titulo": "El Quijote", "autor": "Miguel de Cervantes"},
    {"id": 2, "titulo": "La hojarasca", "autor": "Gabriel Garcia Marquez"}
]

# Ruta para obtener todos los libros
@app.route('/libros', methods = ['GET'])

def obtener_libros():
    return jsonify(libros), 200

#Ruta para agregar un nuevo libro
@app.route('/libros', methods = ['POST'])

def agregar_libro():
    nuevo_libro = request.get_json()
    libros.append(nuevo_libro)
    return jsonify(nuevo_libro), 201

# Ruta para obtener un libro por su ID
@app.route('/libros/<int:id>', methods = ['GET'])

def obtener_libro(id):
    libro = next((libro for libro in libros if libro['id'] == id), None)
    if libro:
        return jsonify(libro), 200
    return jsonify({"error": "Libro no encontrado"}), 404

#Ruta para eliminar un libro por su ID

@app.route('/libros/<int:id>', methods = ['DELETE'])

def eliminar_libro(id):
    global libros
    libros = [libro for libro in libros if libro['id'] != id]
    return jsonify({"message": "Libro eliminado"}), 200

if __name__ == '__main__':
    app.run(debug = True)
