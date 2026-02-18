#1.- abrir menu de los productos con pillow para hacer un grid de imagenes, usar un spinner para cada producto y un boton final para agregar al carro.
#2.- Al comprar mostrar una pantalla de resumen de la venta: id_venta, nombre_empleado productos, cantidades, precio individual
# precio total por una cantidad del mismo articulo y precio total de todos los articulos.

#logica del programa: crear un grid(cuadricula con una serie de productos), cada objeto tendrá imagen, nombre del articulo, y un spinner
# cada spinner estará conectado a la tabla "detalle_venta" en la columna de cantidad
from appJar import gui
import mysql.connector
from datetime import datetime

# Variables globales para los datos
corazon_inventario = 0
corazon_precio = 0
ojo_inventario = 0
ojo_precio = 0
higado_inventario = 0
higado_precio = 0
rinon_inventario = 0
rinon_precio = 0
pulmon_inventario = 0
pulmon_precio = 0
pancreas_inventario = 0
pancreas_precio = 0

def conectar_db():
    """Crea una nueva conexión a la base de datos"""
    return mysql.connector.connect(host="localhost", user="root", passwd="Gaturrano1")

def cargar_datos_organos():#vaciamos los datos de la base de datos a las variables globales
    global corazon_inventario, corazon_precio #creamos variables globales para usarlas fuera y dentro de la funcion
    global ojo_inventario, ojo_precio
    global higado_inventario, higado_precio
    global rinon_inventario, rinon_precio
    global pulmon_inventario, pulmon_precio
    global pancreas_inventario, pancreas_precio

    # Usar una nueva conexión cada vez para obtener los datos más recientes
    conexion = conectar_db()
    cursor = conexion.cursor(buffered=True)#permite hacer nuevas consultas sin vaciar datos de la consulta anterior
    cursor.execute("use organos")

    # Corazón
    cursor.execute("select * from inventario where nombre='corazon'")
    corazon_fila = cursor.fetchone()#obtenemos la fila completa = (1, 'corazon', 11, Decimal('6.00'), Decimal('8.00'))
    if corazon_fila:#verificamos que la fila no esté vacía o sea None
        corazon_inventario = corazon_fila[2] #tomamos el valor de la pos. 3 (existencia)
        corazon_precio = float(corazon_fila[4])  #tomamos el valor de la pos. 3 y Convertimos a float ya que es Decimal

# Ahora hacemos lo mismo para los demás órganos

    # Ojo
    cursor.execute("select * from inventario where nombre='ojo'")
    ojo_fila = cursor.fetchone()
    if ojo_fila:
        ojo_inventario = ojo_fila[2]
        ojo_precio = float(ojo_fila[4])

    # Hígado
    cursor.execute("select * from inventario where nombre='higado'")
    higado_fila = cursor.fetchone()
    if higado_fila:
        higado_inventario = higado_fila[2]
        higado_precio = float(higado_fila[4])

    # Riñón
    cursor.execute("select * from inventario where nombre='rinon'")
    rinon_fila = cursor.fetchone()
    if rinon_fila:
        rinon_inventario = rinon_fila[2]
        rinon_precio = float(rinon_fila[4])

    # Pulmón
    cursor.execute("select * from inventario where nombre='pulmon'")
    pulmon_fila = cursor.fetchone()
    if pulmon_fila:
        pulmon_inventario = pulmon_fila[2]
        pulmon_precio = float(pulmon_fila[4])

    # Páncreas
    cursor.execute("select * from inventario where nombre='pancreas'")
    pancreas_fila = cursor.fetchone()
    if pancreas_fila:
        pancreas_inventario = pancreas_fila[2]
        pancreas_precio = float(pancreas_fila[4])

    cursor.close()
    conexion.close()

def actualizar_etiquetas():
    """Actualiza todas las etiquetas con los nuevos datos de inventario"""
    app.setLabel("lbl_corazon", "Corazón\nInventario: {}\nPrecio: ₿{} c/u".format(corazon_inventario, corazon_precio))
    app.setLabel("lbl_ojo", "Ojo\nInventario: {}\nPrecio: ₿{} c/u".format(ojo_inventario, ojo_precio))
    app.setLabel("lbl_higado", "Hígado\nInventario: {}\nPrecio: ₿{} c/u".format(higado_inventario, higado_precio))
    app.setLabel("lbl_rinon", "Riñón\nInventario: {}\nPrecio: ₿{} c/u".format(rinon_inventario, rinon_precio))
    app.setLabel("lbl_pulmon", "Pulmón\nInventario: {}\nPrecio: ₿{} c/u".format(pulmon_inventario, pulmon_precio))
    app.setLabel("lbl_pancreas", "Páncreas\nInventario: {}\nPrecio: ₿{} c/u".format(pancreas_inventario, pancreas_precio))

#    ↑↑↑↑   usamos esta funcion para actualizar las etiquetas con los datos de la funcion cargar_datos_organos despues de cada compra
#    ↑↑↑   .format() inserta los valores del final en las llaves {} de la cadena de texto

app = gui("Dark Web", "650x600")
app.setSticky("news")# hace que los elementos se expandan en todas las direcciones dentro de su celda
app.setExpand("both")# hace que los elementos se expandan para llenar el espacio disponible
app.setBg("black")
app.setFg("red")

# Cargar datos iniciales desde la base de datos
cargar_datos_organos()#vaciar datos de la base de datos a las variables globales nombre-organo_inventario y nombre-organo_precio

# ---------------------------
# INTERFAZ GRÁFICA
# ---------------------------

# CORAZÓN
etiqueta_corazon = "Corazón\nInventario: {}\nPrecio: ₿{} c/u".format(corazon_inventario, corazon_precio)
app.startFrame("prod_corazon", row=0, column=0)#lo posicionamos en la parte superior izquierda de la cuadricula
app.addImage("img_corazon", "imagenes/corazon.gif")
app.setImageSize("img_corazon", 150, 150)
app.addLabel("lbl_corazon", etiqueta_corazon)
app.addSpinBoxRange("spin_corazon", 0, 20)
app.stopFrame()

# OJO
etiqueta_ojo = "Ojo\nInventario: {}\nPrecio: ₿{} c/u".format(ojo_inventario, ojo_precio)
app.startFrame("prod_ojo", row=0, column=1)#lo posicionamos en la parte superior central de la cuadricula
app.addImage("img_ojo", "imagenes/ojo.gif")
app.setImageSize("img_ojo", 150, 150)
app.addLabel("lbl_ojo", etiqueta_ojo)
app.addSpinBoxRange("spin_ojo", 0, 20)
app.stopFrame()

# HÍGADO
etiqueta_higado = "Hígado\nInventario: {}\nPrecio: ₿{} c/u".format(higado_inventario, higado_precio)
app.startFrame("prod_higado", row=0, column=2)#lo posicionamos en la parte superior derecha de la cuadricula
app.addImage("img_higado", "imagenes/higado.gif")
app.setImageSize("img_higado", 150, 150)
app.addLabel("lbl_higado", etiqueta_higado)
app.addSpinBoxRange("spin_higado", 0, 20)
app.stopFrame()

# RIÑÓN
etiqueta_rinon = "Riñón\nInventario: {}\nPrecio: ₿{} c/u".format(rinon_inventario, rinon_precio)
app.startFrame("prod_rinon", row=1, column=0)#lo posicionamos en la parte media izquierda de la cuadricula
app.addImage("img_rinon", "imagenes/rinon.gif")
app.setImageSize("img_rinon", 150, 150)
app.addLabel("lbl_rinon", etiqueta_rinon)
app.addSpinBoxRange("spin_rinon", 0, 20)
app.stopFrame()

# PULMÓN
etiqueta_pulmon = "Pulmón\nInventario: {}\nPrecio: ₿{} c/u".format(pulmon_inventario, pulmon_precio)
app.startFrame("prod_pulmon", row=1, column=1)#lo posicionamos en la parte media central de la cuadricula
app.addImage("img_pulmon", "imagenes/pulmon.gif")
app.setImageSize("img_pulmon", 150, 150)
app.addLabel("lbl_pulmon", etiqueta_pulmon)
app.addSpinBoxRange("spin_pulmon", 0, 20)
app.stopFrame()

# PÁNCREAS
etiqueta_pancreas = "Páncreas\nInventario: {}\nPrecio: ₿{} c/u".format(pancreas_inventario, pancreas_precio)
app.startFrame("prod_pancreas", row=1, column=2)#lo posicionamos en la parte media derecha de la cuadricula
app.addImage("img_pancreas", "imagenes/pancreas.gif")
app.setImageSize("img_pancreas", 150, 150)
app.addLabel("lbl_pancreas", etiqueta_pancreas)
app.addSpinBoxRange("spin_pancreas", 0, 20)
app.stopFrame()

# CONFIGURACIÓN DE SPINNERS
app.setSpinBoxBg("spin_corazon", "red")
app.setSpinBoxFg("spin_corazon", "black")
app.setSpinBoxBg("spin_ojo", "red")
app.setSpinBoxFg("spin_ojo", "black")
app.setSpinBoxBg("spin_higado", "red")
app.setSpinBoxFg("spin_higado", "black")
app.setSpinBoxBg("spin_rinon", "red")
app.setSpinBoxFg("spin_rinon", "black")
app.setSpinBoxBg("spin_pulmon", "red")
app.setSpinBoxFg("spin_pulmon", "black")
app.setSpinBoxBg("spin_pancreas", "red")
app.setSpinBoxFg("spin_pancreas", "black")

# ---------------------------
# BOTÓN COMPRAR
# ---------------------------
def comprar(btn):
    # Obtener cantidades
    cantidad_corazon = int(app.getSpinBox("spin_corazon")) # NO confundir con corazon_inventario.
    cantidad_ojo = int(app.getSpinBox("spin_ojo")) #este es el valor que el usuario selecciona en el spinner
    cantidad_higado = int(app.getSpinBox("spin_higado")) #lo pasamos a una variable para facilitar su uso
    cantidad_rinon = int(app.getSpinBox("spin_rinon")) #lo convertimos en int porque 'getSpinBox' devuelve string
    cantidad_pulmon = int(app.getSpinBox("spin_pulmon"))
    cantidad_pancreas = int(app.getSpinBox("spin_pancreas"))

    # Verificar que al menos se compre algo
    if (cantidad_corazon + cantidad_ojo + cantidad_higado + 
        cantidad_rinon + cantidad_pulmon + cantidad_pancreas) == 0:
        app.errorBox("Error", "No has seleccionado ningún producto para comprar")
        return

    resumen = "Resumen de la compra:\n\n"
    total_compra = 0 #creamos una variable para ir sumando el total de la compra

    # Conectar para actualizar la base de datos
    conexion = conectar_db()
    cursor = conexion.cursor()
    cursor.execute("use organos")

    # Procesar cada órgano y calcular total
    productos_comprados = [] #creamos una lista para almacenar los productos comprados
    
    if cantidad_corazon > 0: #si la cantidad es mayor a 0, procedemos a calcular el total
        total_corazon = cantidad_corazon * corazon_precio
        total_compra += total_corazon #sumamos el costo del corazón al total general de la compra
        resumen += "Corazón - Cantidad: {}, Precio unitario: ₿{}, Total: ₿{}\n".format(
            cantidad_corazon, corazon_precio, total_corazon)#sumamos cadenas de texto a la variable resumen
        nuevo_inventario_corazon = corazon_inventario - cantidad_corazon
        cursor.execute("UPDATE inventario SET existencia = %s WHERE nombre = 'corazon'", (nuevo_inventario_corazon,))
        productos_comprados.append(('corazon', cantidad_corazon, corazon_precio)) #agregamos estos datos a la lista

    if cantidad_ojo > 0:
        total_ojo = cantidad_ojo * ojo_precio
        total_compra += total_ojo
        resumen += "Ojo - Cantidad: {}, Precio unitario: ₿{}, Total: ₿{}\n".format(
            cantidad_ojo, ojo_precio, total_ojo)
        nuevo_inventario_ojo = ojo_inventario - cantidad_ojo
        cursor.execute("UPDATE inventario SET existencia = %s WHERE nombre = 'ojo'", (nuevo_inventario_ojo,))
        productos_comprados.append(('ojo', cantidad_ojo, ojo_precio))

    if cantidad_higado > 0:
        total_higado = cantidad_higado * higado_precio
        total_compra += total_higado
        resumen += "Hígado - Cantidad: {}, Precio unitario: ₿{}, Total: ₿{}\n".format(
            cantidad_higado, higado_precio, total_higado)
        nuevo_inventario_higado = higado_inventario - cantidad_higado
        cursor.execute("UPDATE inventario SET existencia = %s WHERE nombre = 'higado'", (nuevo_inventario_higado,))
        productos_comprados.append(('higado', cantidad_higado, higado_precio))

    if cantidad_rinon > 0:
        total_rinon = cantidad_rinon * rinon_precio
        total_compra += total_rinon
        resumen += "Riñón - Cantidad: {}, Precio unitario: ₿{}, Total: ₿{}\n".format(
            cantidad_rinon, rinon_precio, total_rinon)
        nuevo_inventario_rinon = rinon_inventario - cantidad_rinon
        cursor.execute("UPDATE inventario SET existencia = %s WHERE nombre = 'rinon'", (nuevo_inventario_rinon,))
        productos_comprados.append(('rinon', cantidad_rinon, rinon_precio))

    if cantidad_pulmon > 0:
        total_pulmon = cantidad_pulmon * pulmon_precio
        total_compra += total_pulmon
        resumen += "Pulmón - Cantidad: {}, Precio unitario: ₿{}, Total: ₿{}\n".format(
            cantidad_pulmon, pulmon_precio, total_pulmon)
        nuevo_inventario_pulmon = pulmon_inventario - cantidad_pulmon
        cursor.execute("UPDATE inventario SET existencia = %s WHERE nombre = 'pulmon'", (nuevo_inventario_pulmon,))
        productos_comprados.append(('pulmon', cantidad_pulmon, pulmon_precio))

    if cantidad_pancreas > 0:
        total_pancreas = cantidad_pancreas * pancreas_precio
        total_compra += total_pancreas
        resumen += "Páncreas - Cantidad: {}, Precio unitario: ₿{}, Total: ₿{}\n".format(
            cantidad_pancreas, pancreas_precio, total_pancreas)
        nuevo_inventario_pancreas = pancreas_inventario - cantidad_pancreas
        cursor.execute("UPDATE inventario SET existencia = %s WHERE nombre = 'pancreas'", (nuevo_inventario_pancreas,))
        productos_comprados.append(('pancreas', cantidad_pancreas, pancreas_precio))

# la lista quedaría algo como esto: [('ojo', 2, 10.5), ('higado', 1, 25.0), ('rinon', 3, 15.75), ('pulmon', 1, 30.0), ('pancreas', 2, 40.0)]
    # Agregar total general
    resumen += "\nTOTAL A PAGAR: ₿{}".format(total_compra)

    # REGISTRAR LA VENTA EN LA TABLA ventas
    fecha_actual = datetime.now()
    cursor.execute("INSERT INTO ventas (fecha_venta, total) VALUES (%s, %s)", 
                   (fecha_actual, total_compra))
    
    # Obtener el id_venta recién insertado
    id_venta = cursor.lastrowid #lastrowid nos da el id del ultimo registro insertado
    
    # REGISTRAR LOS DETALLES EN LA TABLA detalle_venta
    for producto in productos_comprados: #creamos una fila por cada producto comprado, todos con el mismo id_venta
        nombre, cantidad, precio = producto
        cursor.execute("""
            INSERT INTO detalle_venta (id_venta, nombre, cantidad, precio) 
            VALUES (%s, %s, %s, %s)
        """, (id_venta, nombre, cantidad, precio))

    # Confirmar cambios en la base de datos
    conexion.commit()
    cursor.close()
    conexion.close()

    # Mostrar resumen
    app.infoBox("Resumen de compra", resumen)
    
    # Recargar datos frescos de la base de datos y actualizar interfaz
    cargar_datos_organos()
    actualizar_etiquetas()
    
    # Resetear los spinners
    app.setSpinBox("spin_corazon", 0)
    app.setSpinBox("spin_ojo", 0)
    app.setSpinBox("spin_higado", 0)
    app.setSpinBox("spin_rinon", 0)
    app.setSpinBox("spin_pulmon", 0)
    app.setSpinBox("spin_pancreas", 0)

app.addButton("Comprar", comprar, row=3, column=1)
app.setButtonBg("Comprar", "red")
app.setButtonFg("Comprar", "black")

app.go()



















