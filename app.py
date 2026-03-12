from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista simple para guardar tareas en memoria
tareas = []

@app.route('/')
def inicio():
    return render_template('index.html', tareas=tareas)

@app.route('/agregar', methods=['POST'])
def agregar_tarea():
    titulo = request.form.get('titulo')

    if titulo and titulo.strip():
        tarea = {
            'id': len(tareas) + 1,
            'titulo': titulo,
            'completada': False
        }
        tareas.append(tarea)

    return redirect(url_for('inicio'))

@app.route('/completar/<int:id_tarea>')
def completar_tarea(id_tarea):
    for tarea in tareas:
        if tarea['id'] == id_tarea:
            tarea['completada'] = not tarea['completada']
            break

    return redirect(url_for('inicio'))

@app.route('/eliminar/<int:id_tarea>')
def eliminar_tarea(id_tarea):
    global tareas
    tareas = [tarea for tarea in tareas if tarea['id'] != id_tarea]
    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(debug=True)