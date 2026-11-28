from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None
    if request.method == 'POST':
        n1 = float(request.form['nota1'])
        n2 = float(request.form['nota2'])
        n3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])
        
        promedio = (n1 + n2 + n3) / 3
        
        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"
            
    return render_template('ejercicio1.html', promedio=promedio, estado=estado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_mas_largo = None
    cantidad_caracteres = None
    if request.method == 'POST':
        nom1 = request.form['nombre1']
        nom2 = request.form['nombre2']
        nom3 = request.form['nombre3']
        
        nombres = [nom1, nom2, nom3]
        nombre_mas_largo = max(nombres, key=len)
        cantidad_caracteres = len(nombre_mas_largo)
        
    return render_template('ejercicio2.html', nombre=nombre_mas_largo, cantidad=cantidad_caracteres)

if __name__ == '__main__':
    app.run(debug=True)