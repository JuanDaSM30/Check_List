# Lista de Tareas

1. # Descripción del proyecto
Este proyecto es una aplicación web de python sencilla desarrollada con Flask. Permite al usuario gestionar una lista de tareas desde el navegador.

2. # Funciones del proyecto
- Mostrar todas las tareas creadas en una lista
- Crear mas tareas nuevas y agregarlas a la lista
- Marcar tareas como completadas y subrayarlas en la lista
- Eliminar tareas de la lista

3. # Funciones de Flask utilizadas
- "@app.route()": define las rutas de la aplicación
- "render_template()": Muestra la página HTML
- "request.form": obtiene los datos enviados desde el forms
- "redirect()": mueve al usuario a otra ruta
- "url_for()": Crea rutas dinámicamente

4. # Cómo ejecutar el proyecto

    1. Asegúrate de tener Python 3 instalado
    2. Instalar las dependencias: Ejecuta el siguiente comando para instalar las librerías desde el archivo

        pip install -r requirementos.txt
    3. En la terminal, estando eon la carpeta del proyecto, ejecuta:
        python app.py
        # deverias ver algo como Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)
    4. Abre tu navegador webpon en el URL:
        http://127.0.0.1:5000/