# Importar la librería appJar para crear interfaces gráficas
from appJar import gui
# Importar la librería para conectarse a bases de datos MySQL
import mysql.connector
# Importar la clase datetime para manejar fechas y horas
from datetime import datetime

# ============================================================================
# FUNCIONES DE BASE DE DATOS
# ============================================================================

# Función para establecer la conexión a la base de datos
def conectar_db():
    """
    Crea una nueva conexión a la base de datos MySQL.
    Retorna un objeto de conexión que se puede usar para ejecutar consultas.
    """
    # Conectarse al servidor MySQL con los parámetros especificados
    return mysql.connector.connect(
        host="localhost",  # Dirección del servidor (en este caso, la máquina local)
        user="root",  # Usuario de MySQL
        passwd="Gaturrano1",  # Contraseña del usuario de MySQL
        database="organos"  # Nombre de la base de datos a la que conectarse
    )

# ============================================================================
# FUNCIÓN PRINCIPAL DE BÚSQUEDA
# ============================================================================

# Función para buscar una venta específica por su ID
def buscar_venta_por_id(id_venta):
    """
    Busca una venta por su ID en la base de datos.
    Retorna un diccionario con los datos de la venta y sus detalles,
    o None si no encuentra la venta o hay un error.
    """
    try:
        # Establecer conexión a la base de datos llamando a la función conectar_db()
        conexion = conectar_db()
        # Crear un cursor con dictionary=True para acceder a los resultados por nombre de columna
        # en lugar de por índice numérico
        cursor = conexion.cursor(dictionary=True)
        
        # Ejecutar consulta SQL para obtener los datos principales de la venta
        # %s es un marcador de posición que previene inyección SQL
        cursor.execute("""
            SELECT id_venta, fecha_venta, total 
            FROM ventas 
            WHERE id_venta = %s
        """, (id_venta,))  # Pasar el ID como parámetro seguro
        
        # Obtener un solo resultado (la primera fila que coincida con la búsqueda)
        venta = cursor.fetchone()
        
        # Si no se encontró ninguna venta con ese ID, retornar None
        if not venta:
            return None
        
        # Buscar detalles de los productos comprados en esa venta específica
        cursor.execute("""
            SELECT nombre, cantidad, precio 
            FROM detalle_venta 
            WHERE id_venta = %s
        """, (id_venta,))  # Pasar el ID nuevamente para obtener los detalles
        
        # Obtener todos los detalles de productos de esta venta
        detalles = cursor.fetchall()
        
        # Cerrar el cursor para liberar recursos
        cursor.close()
        # Cerrar la conexión a la base de datos
        conexion.close()
        
        # Retornar un diccionario con dos claves: venta y detalles
        return {#poner los valores en su respectivo campo, metodos basicos de diccionarios
            'venta': venta,  # Información principal de la venta (ID, fecha, total)
            'detalles': detalles  # Lista de productos comprados en esa venta
        }
        
    # Capturar cualquier error de conexión o consulta a MySQL
    except mysql.connector.Error as err:
        # Mostrar el mensaje de error en la consola
        print(f"Error de base de datos: {err}")
        # Retornar None para indicar que hubo un error
        return None

# ============================================================================
# FUNCIONES DE FORMATO
# ============================================================================

# Función para formatear fechas de manera más legible
def formatear_fecha(fecha):
    """
    Formatea la fecha para mostrarla mejor en la interfaz.
    Convierte un objeto datetime a un string con formato legible.
    """
    # Verificar si el parámetro es un objeto datetime
    if isinstance(fecha, datetime):
        # Convertir a formato: día/mes/año hora:minuto:segundo (ej: 25/12/2023 14:30:45)
        return fecha.strftime("%d/%m/%Y %H:%M:%S")
    # Si no es datetime, convertir a string genérico
    return str(fecha)

# ============================================================================
# FUNCIONES DE LA INTERFAZ GRÁFICA
# ============================================================================

# Función que se ejecuta al presionar el botón Buscar
def buscar_venta(btn):
    """
    Función que se ejecuta al presionar el botón Buscar.
    Lee el ID ingresado, busca la venta en la BD y muestra los resultados.
    """
    # Obtener el texto ingresado en el campo de entrada "id_venta"
    id_texto = app.getEntry("id_venta")
    
    # Verificar que el campo no esté vacío
    if not id_texto:
        # Mostrar un cuadro de error si no hay texto
        app.errorBox("Error", "Por favor ingresa un ID de venta")
        # Detener la ejecución de la función
        return
    
    # Intentar convertir el texto a un número entero
    try:
        id_venta = int(id_texto)
    # Si la conversión falla, mostrar error
    except ValueError:
        app.errorBox("Error", "El ID debe ser un número entero")
        return
    
    # Buscar la venta en la base de datos usando el ID ingresado
    resultado = buscar_venta_por_id(id_venta)
    
    # Si no se encontró la venta (resultado es None)
    if not resultado:
        # Mostrar mensaje de error
        app.errorBox("No encontrado", f"No se encontró ninguna venta con ID: {id_venta}")
        # Limpiar el área de texto de detalles
        app.clearTextArea("detalles_venta")
        # Mostrar mensaje indicando que no se encontró
        app.setLabel("info_venta", "Venta no encontrada")
        return
    
    # Extraer los datos de la venta del resultado
    venta = resultado['venta']  # Información principal de la venta
    detalles = resultado['detalles']  # Lista de productos comprados
    
    # Construir el texto con información principal de la venta
    info_texto = f"ID Venta: {venta['id_venta']}\n"  # Mostrar ID
    info_texto += f"Fecha: {formatear_fecha(venta['fecha_venta'])}\n"  # Mostrar fecha formateada
    info_texto += f"Total: ₿{venta['total']:.2f}"  # Mostrar total con símbolo de Bitcoin y 2 decimales
    
    # Mostrar la información principal en la etiqueta "info_venta"
    app.setLabel("info_venta", info_texto)
    
    # Construir el texto con los detalles de los productos comprados
    if detalles:  # Si hay productos en la venta
        # Crear encabezado para la sección de productos
        detalles_texto = "PRODUCTOS COMPRADOS:\n"
        # Agregar línea de separación
        detalles_texto += "=" * 50 + "\n"
        
        # Iterar sobre cada producto comprado
        for detalle in detalles:
            # Calcular el subtotal multiplicando cantidad por precio unitario
            subtotal = detalle['cantidad'] * detalle['precio']
            # Agregar nombre del producto con la primera letra en mayúscula
            detalles_texto += f"• {detalle['nombre'].title()}\n"
            # Agregar cantidad comprada
            detalles_texto += f"  Cantidad: {detalle['cantidad']}\n"
            # Agregar precio unitario con 2 decimales
            detalles_texto += f"  Precio unitario: ₿{detalle['precio']:.2f}\n"
            # Agregar subtotal (cantidad × precio)
            detalles_texto += f"  Subtotal: ₿{subtotal:.2f}\n"
            # Agregar línea separadora entre productos
            detalles_texto += "-" * 30 + "\n"
        
        # Agregar resumen con la cantidad de productos diferentes comprados
        detalles_texto += f"\nTotal de productos diferentes: {len(detalles)}"
        
    # Si no hay productos en la venta
    else:
        detalles_texto = "No se encontraron productos para esta venta"
    
    # Mostrar el texto de detalles en el área de texto "detalles_venta"
    app.setTextArea("detalles_venta", detalles_texto) #este metodo reemplaza las cadenas del mismo tipo

# Función para listar las últimas ventas registradas
def listar_ultimas_ventas():
    """
    Muestra las últimas 5 ventas registradas para que el usuario 
    tenga referencias de IDs válidos de ventas.
    """
    try:
        # Conectarse a la base de datos
        conexion = conectar_db()
        # Crear un cursor (sin dictionary=True porque no necesitamos nombres de columna)
        cursor = conexion.cursor()
        
        # Ejecutar consulta para obtener las últimas 5 ventas
        # ORDER BY id_venta DESC ordena de mayor a menor (las más recientes primero)
        # LIMIT 5 limita a solo 5 resultados
        cursor.execute("""
            SELECT id_venta, fecha_venta, total 
            FROM ventas 
            ORDER BY id_venta DESC 
            LIMIT 5
        """)
        
        # Obtener todos los resultados de la consulta
        ventas = cursor.fetchall()
        
        # Cerrar el cursor para liberar recursos
        cursor.close()
        # Cerrar la conexión a la base de datos
        conexion.close()
        
        # Si se encontraron ventas
        if ventas:
            # Crear encabezado para la sección de ventas recientes
            texto = "ÚLTIMAS 5 VENTAS (para referencia):\n"
            # Agregar línea de separación
            texto += "=" * 40 + "\n"
            # Iterar sobre cada venta encontrada
            for venta in ventas:
                # venta[0] = ID, venta[1] = fecha, venta[2] = total
                # Agregar información de cada venta en una línea
                texto += f"ID: {venta[0]} - Fecha: {formatear_fecha(venta[1])} - Total: ₿{venta[2]:.2f}\n"
            # Retornar el texto con todas las ventas
            return texto
        # Si no hay ventas en el sistema
        else:
            return "No hay ventas registradas en el sistema"
            
    # Capturar errores de base de datos
    except mysql.connector.Error as err:
        return f"Error al cargar ventas recientes: {err}"

# ============================================================================
# CREACIÓN DE LA INTERFAZ GRÁFICA
# ============================================================================

# Crear la ventana principal de la aplicación
# Título: "Consultor de Ventas - Carnicería"
# Tamaño: 700 píxeles de ancho x 600 píxeles de alto
app = gui("Consultor de Ventas - Carnicería", "700x600")

# Configurar el comportamiento sticky (pegado) de los elementos en direcciones
# "news" = norte, este, oeste, sur (todos los lados se expanden)
app.setSticky("news")
# Hacer que los elementos se expandan para llenar el espacio disponible
app.setExpand("both")
# Establecer fondo negro
app.setBg("black")
# Establecer color de texto predeterminado en rojo
app.setFg("red")
# Establecer tamaño de fuente predeterminado a 12 píxeles
app.setFont(12)

# ============================================================================
# SECCIÓN 1: TÍTULO
# ============================================================================

# Crear una etiqueta con el título principal
# Parámetros: (nombre, texto, fila, columna, ancho en columnas)
app.addLabel("titulo", "CONSULTOR DE VENTAS", 0, 0, 2)
# Cambiar fondo de la etiqueta a rojo oscuro
app.setLabelBg("titulo", "darkred")
# Cambiar color de texto de la etiqueta a blanco
app.setLabelFg("titulo", "white")
# Establecer altura de la etiqueta a 3 líneas
app.setLabelHeight("titulo", 3)

# ============================================================================
# SECCIÓN 2: CAMPO DE BÚSQUEDA
# ============================================================================

# Crear una etiqueta para indicar qué hacer
app.addLabel("lbl_id", "Ingresa el ID de la venta:", 1, 0)
# Cambiar color de texto a blanco
app.setLabelFg("lbl_id", "white")
# Crear un campo de entrada de texto para el ID
# Parámetros: (nombre, fila, columna)
app.addEntry("id_venta", 1, 1)
# Establecer ancho del campo de entrada a 10 caracteres
app.setEntryWidth("id_venta", 10)

# ============================================================================
# SECCIÓN 3: BOTÓN BUSCAR
# ============================================================================

# Crear un botón que ejecuta la función buscar_venta al hacer clic
# Parámetros: (texto, función, fila, columna, ancho)
app.addButton("Buscar", buscar_venta, 2, 0, 2)
# Cambiar fondo del botón a rojo
app.setButtonBg("Buscar", "red")
# Cambiar color de texto del botón a negro
app.setButtonFg("Buscar", "black")
# Establecer altura del botón a 2 líneas
app.setButtonHeight("Buscar", 2)

# ============================================================================
# SECCIÓN 4: INFORMACIÓN DE LA VENTA
# ============================================================================

# Crear una etiqueta para mostrar información principal de la venta
# Inicialmente muestra un mensaje de instrucción
app.addLabel("info_venta", "Ingresa un ID y presiona Buscar", 3, 0, 2)
# Cambiar fondo a rojo oscuro
app.setLabelBg("info_venta", "darkred")
# Cambiar color de texto a blanco
app.setLabelFg("info_venta", "white")
# Establecer altura a 4 líneas para mostrar múltiples líneas de información
app.setLabelHeight("info_venta", 4)

# ============================================================================
# SECCIÓN 5: DETALLES DE LA VENTA
# ============================================================================

# Crear una etiqueta que dice "Detalles de la Venta:"
app.addLabel("lbl_detalles", "Detalles de la Venta:", 4, 0, 2)
# Cambiar color de texto a blanco
app.setLabelFg("lbl_detalles", "white")
# Crear un área de texto para mostrar detalles (no editable por defecto)
# Parámetros: (nombre, fila, columna, ancho)
app.addTextArea("detalles_venta", 5, 0, 2)
# Establecer altura del área de texto a 15 líneas
app.setTextAreaHeight("detalles_venta", 15)
# Establecer ancho del área de texto a 80 caracteres
app.setTextAreaWidth("detalles_venta", 80)
# Cambiar fondo a negro
app.setTextAreaBg("detalles_venta", "black")
# Cambiar color de texto a verde claro para mejor legibilidad
app.setTextAreaFg("detalles_venta", "lightgreen")

# ============================================================================
# SECCIÓN 6: VENTAS RECIENTES
# ============================================================================

# Crear una etiqueta que dice "Ventas Recientes:"
app.addLabel("lbl_recientes", "Ventas Recientes:", 6, 0, 2)
# Cambiar color de texto a blanco
app.setLabelFg("lbl_recientes", "white")
# Crear un área de texto para mostrar las últimas ventas
app.addTextArea("ventas_recientes", 7, 0, 2)
# Establecer altura del área a 6 líneas
app.setTextAreaHeight("ventas_recientes", 6)
# Establecer ancho del área a 80 caracteres
app.setTextAreaWidth("ventas_recientes", 80)
# Cambiar fondo a azul oscuro
app.setTextAreaBg("ventas_recientes", "darkblue")
# Cambiar color de texto a amarillo para distinguirse del área de detalles
app.setTextAreaFg("ventas_recientes", "yellow")

# ============================================================================
# CARGAR DATOS INICIALES
# ============================================================================

# Llamar a la función que obtiene las últimas 5 ventas
ventas_recientes_texto = listar_ultimas_ventas()
# Mostrar el resultado en el área de texto "ventas_recientes"
app.setTextArea("ventas_recientes", ventas_recientes_texto)

# ============================================================================
# CONFIGURACIÓN DEL FOCO Y ATAJOS
# ============================================================================

# Establecer que el campo "id_venta" sea el elemento con foco al iniciar
# (el cursor aparecerá en ese campo)
app.setFocus("id_venta")

# Función para buscar al presionar la tecla Enter
def presionar_enter(key):
    """
    Esta función se ejecuta cuando el usuario presiona una tecla.
    Si la tecla es Enter, ejecuta la búsqueda.
    """
    # Verificar si la tecla presionada fue Enter (Return)
    if key == "Return":
        # Ejecutar la función de búsqueda
        buscar_venta("Buscar")

# Vincular la tecla Enter a la función presionar_enter
# Cuando el usuario presione Enter en cualquier parte de la ventana, 
# se ejecutará la función presionar_enter
app.bindKey("<Return>", presionar_enter)

# ============================================================================
# INICIAR LA APLICACIÓN
# ============================================================================

# Mostrar la ventana y comenzar a escuchar eventos del usuario
# Esta línea es bloqueante: el programa se quedará aquí hasta que se cierre la ventana
app.go()