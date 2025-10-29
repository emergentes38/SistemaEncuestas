
import sqlite3
import csv
import os
from datetime import datetime, date

DB_FILENAME = "base.db"

# -------------------------
# UTILIDADES DE BASE DE DATOS
# -------------------------
def conectar(db=DB_FILENAME):
    return sqlite3.connect(db)

def tabla_existe(conn, tabla):
    c = conn.cursor()
    c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (tabla,))
    return c.fetchone() is not None

def recrear_base():
    """Elimina base.db y crea esquema desde cero."""
    if os.path.exists(DB_FILENAME):
        os.remove(DB_FILENAME)
        print("Archivo base.db eliminado.")
    crear_tablas_y_datos()

# -------------------------
# CREAR TABLAS Y DATOS DE EJEMPLO
# -------------------------
def crear_tablas_y_datos():
    conn = conectar()
    c = conn.cursor()

    # USUARIOS (usado en muchos módulos)
    c.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        correo TEXT,
        rol TEXT,
        ci TEXT,
        descripcion TEXT
    )""")

    # ENCUESTAS
    c.execute("""
    CREATE TABLE IF NOT EXISTS encuestas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        descripcion TEXT,
        fecha_creacion TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS preguntas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_encuesta INTEGER,
        texto_pregunta TEXT,
        tipo TEXT,
        FOREIGN KEY(id_encuesta) REFERENCES encuestas(id)
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS respuestas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_pregunta INTEGER,
        id_usuario INTEGER,
        respuesta_texto TEXT,
        valor REAL,
        FOREIGN KEY(id_pregunta) REFERENCES preguntas(id),
        FOREIGN KEY(id_usuario) REFERENCES usuarios(id)
    )""")

    # PRODUCTOS / VENTAS
    c.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        precio REAL,
        stock INTEGER,
        categoria TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        email TEXT,
        telefono TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS ventas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_cliente INTEGER,
        fecha TEXT,
        total REAL,
        FOREIGN KEY(id_cliente) REFERENCES clientes(id)
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS detalle_venta (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_venta INTEGER,
        id_producto INTEGER,
        cantidad INTEGER,
        subtotal REAL,
        FOREIGN KEY(id_venta) REFERENCES ventas(id),
        FOREIGN KEY(id_producto) REFERENCES productos(id)
    )""")

    # SERVICIOS / RESERVAS
    c.execute("""
    CREATE TABLE IF NOT EXISTS servicios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        descripcion TEXT,
        precio REAL
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS reservas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_usuario INTEGER,
        id_servicio INTEGER,
        fecha TEXT,
        hora TEXT,
        estado TEXT,
        FOREIGN KEY(id_usuario) REFERENCES usuarios(id),
        FOREIGN KEY(id_servicio) REFERENCES servicios(id)
    )""")

    # ASISTENCIAS
    c.execute("""
    CREATE TABLE IF NOT EXISTS materias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        docente TEXT,
        grupo TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        carrera TEXT,
        correo TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS asistencias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_materia INTEGER,
        id_estudiante INTEGER,
        fecha TEXT,
        presente INTEGER,
        FOREIGN KEY(id_materia) REFERENCES materias(id),
        FOREIGN KEY(id_estudiante) REFERENCES estudiantes(id)
    )""")

    # PACIENTES / CONSULTAS
    c.execute("""
    CREATE TABLE IF NOT EXISTS pacientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        edad INTEGER,
        sexo TEXT,
        telefono TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS medicos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        especialidad TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS consultas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_paciente INTEGER,
        id_medico INTEGER,
        fecha TEXT,
        diagnostico TEXT,
        FOREIGN KEY(id_paciente) REFERENCES pacientes(id),
        FOREIGN KEY(id_medico) REFERENCES medicos(id)
    )""")

    # PAQUETES / TURISMO
    c.execute("""
    CREATE TABLE IF NOT EXISTS paquetes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        destino TEXT,
        precio REAL,
        duracion TEXT,
        descripcion TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS reservas_paquete (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_paquete INTEGER,
        id_cliente INTEGER,
        fecha_reserva TEXT,
        FOREIGN KEY(id_paquete) REFERENCES paquetes(id),
        FOREIGN KEY(id_cliente) REFERENCES clientes(id)
    )""")

    # BLOG
    c.execute("""
    CREATE TABLE IF NOT EXISTS categorias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        descripcion TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS articulos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        contenido TEXT,
        id_usuario INTEGER,
        id_categoria INTEGER,
        fecha TEXT,
        FOREIGN KEY(id_usuario) REFERENCES usuarios(id),
        FOREIGN KEY(id_categoria) REFERENCES categorias(id)
    )""")

    # INVENTARIO EQUIPOS
    c.execute("""
    CREATE TABLE IF NOT EXISTS equipos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        estado TEXT,
        ubicacion TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS prestamos_equipos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_equipo INTEGER,
        id_usuario INTEGER,
        fecha_prestamo TEXT,
        fecha_devolucion TEXT,
        FOREIGN KEY(id_equipo) REFERENCES equipos(id),
        FOREIGN KEY(id_usuario) REFERENCES usuarios(id)
    )""")

    # BIBLIOTECA
    c.execute("""
    CREATE TABLE IF NOT EXISTS libros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        autor TEXT,
        año INTEGER,
        disponible INTEGER
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS prestamos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_libro INTEGER,
        id_usuario INTEGER,
        fecha_prestamo TEXT,
        fecha_devolucion TEXT,
        FOREIGN KEY(id_libro) REFERENCES libros(id),
        FOREIGN KEY(id_usuario) REFERENCES usuarios(id)
    )""")

    # RECLAMOS
    c.execute("""
    CREATE TABLE IF NOT EXISTS reclamos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_usuario INTEGER,
        asunto TEXT,
        descripcion TEXT,
        fecha TEXT,
        estado TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS respuestas_reclamo (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_reclamo INTEGER,
        contenido TEXT,
        fecha_respuesta TEXT,
        FOREIGN KEY(id_reclamo) REFERENCES reclamos(id)
    )""")

    conn.commit()

    # Insertar datos de ejemplo si la tabla clientes está vacía (evita duplicados)
    c.execute("SELECT COUNT(*) FROM clientes")
    if c.fetchone()[0] == 0:
        c.executemany("INSERT INTO clientes (nombre, email, telefono) VALUES (?, ?, ?)", [
            ("Cliente Uno", "cliente1@example.com", "78901234"),
            ("Cliente Dos", "cliente2@example.com", "78905678"),
        ])
    # Insertar un usuario por defecto Soledad (si no existe por CI)
    c.execute("SELECT COUNT(*) FROM usuarios WHERE ci = ?", ("6760452",))
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO usuarios (nombre, correo, rol, ci, descripcion) VALUES (?, ?, ?, ?, ?)",
                  ("Soledad", "emergentesdos@gmail.com", "estudiante", "6760452", "Estudiante"))
    conn.commit()
    conn.close()
    print("Esquema creado/verificado y datos de ejemplo insertados (si era necesario).")

# -------------------------
# FUNCIONES GENERALES (EXPORT CSV, LISTAR TABLA)
# -------------------------
def exportar_tabla_csv(nombre_tabla, nombre_archivo=None):
    if nombre_archivo is None:
        nombre_archivo = f"{nombre_tabla}.csv"
    conn = conectar()
    c = conn.cursor()
    try:
        c.execute(f"SELECT * FROM {nombre_tabla}")
    except Exception as e:
        print("Error al seleccionar tabla:", e)
        conn.close()
        return
    filas = c.fetchall()
    if not filas:
        print("No hay filas para exportar.")
        conn.close()
        return
    columnas = [descripcion[0] for descripcion in c.description]
    with open(nombre_archivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(columnas)
        for row in filas:
            writer.writerow(row)
    conn.close()
    print(f"Exportado {nombre_tabla} -> {nombre_archivo}")

def listar_tabla(nombre_tabla, limit=100):
    conn = conectar()
    c = conn.cursor()
    try:
        c.execute(f"SELECT * FROM {nombre_tabla} LIMIT ?", (limit,))
    except Exception as e:
        print("Error al listar tabla:", e)
        conn.close()
        return
    filas = c.fetchall()
    columnas = [d[0] for d in c.description]
    for r in filas:
        print(dict(zip(columnas, r)))
    conn.close()

# -------------------------
# MÓDULO: ENCUESTAS
# -------------------------
def crear_encuesta():
    titulo = input("Título de la encuesta: ").strip()
    descripcion = input("Descripción (opcional): ").strip()
    fecha = datetime.utcnow().isoformat()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO encuestas (titulo, descripcion, fecha_creacion) VALUES (?, ?, ?)",
              (titulo, descripcion, fecha))
    conn.commit()
    conn.close()
    print("Encuesta creada.")

def listar_encuestas_cli():
    listar_tabla("encuestas")

def agregar_pregunta_cli():
    listar_encuestas_cli()
    try:
        id_enc = int(input("Id de encuesta: "))
    except ValueError:
        print("Id inválido.")
        return
    texto = input("Texto de la pregunta: ").strip()
    tipo = input("Tipo (texto/numero/escala/seleccion): ").strip() or "texto"
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO preguntas (id_encuesta, texto_pregunta, tipo) VALUES (?, ?, ?)",
              (id_enc, texto, tipo))
    conn.commit()
    conn.close()
    print("Pregunta agregada.")

def responder_pregunta_cli():
    listar_tabla("preguntas")
    try:
        id_p = int(input("Id pregunta a responder: "))
    except ValueError:
        print("Id inválido.")
        return
    id_usuario = input("Id usuario (opcional): ").strip() or None
    respuesta_texto = input("Respuesta (texto): ").strip()
    valor = input("Valor numérico (opcional): ").strip()
    valor_db = float(valor) if valor else None
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO respuestas (id_pregunta, id_usuario, respuesta_texto, valor) VALUES (?, ?, ?, ?)",
              (id_p, id_usuario, respuesta_texto, valor_db))
    conn.commit()
    conn.close()
    print("Respuesta guardada.")

def promedios_por_pregunta():
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT p.id, p.texto_pregunta FROM preguntas p")
    preguntas = c.fetchall()
    if not preguntas:
        print("No hay preguntas.")
        conn.close()
        return
    for p in preguntas:
        c.execute("SELECT AVG(valor) FROM respuestas WHERE id_pregunta = ?", (p[0],))
        avg = c.fetchone()[0]
        print(f"[{p[0]}] {p[1]} -> promedio: {round(avg,2) if avg is not None else 'N/A'}")
    conn.close()

# -------------------------
# MÓDULO: PRODUCTOS / VENTAS
# -------------------------
def agregar_producto_cli():
    nombre = input("Nombre producto: ").strip()
    try:
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
    except ValueError:
        print("Precio o stock inválido.")
        return
    categoria = input("Categoría (opcional): ").strip() or "General"
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO productos (nombre, precio, stock, categoria) VALUES (?, ?, ?, ?)",
              (nombre, precio, stock, categoria))
    conn.commit()
    conn.close()
    print("Producto agregado.")

def listar_productos_cli():
    listar_tabla("productos")

def registrar_venta_cli():
    listar_productos_cli()
    conn = conectar()
    c = conn.cursor()
    cliente = input("Nombre cliente: ").strip()
    email = input("Email cliente (opcional): ").strip()
    telefono = input("Teléfono (opcional): ").strip()
    c.execute("INSERT INTO clientes (nombre, email, telefono) VALUES (?, ?, ?)", (cliente, email, telefono))
    id_cliente = c.lastrowid
    fecha = datetime.utcnow().isoformat()
    c.execute("INSERT INTO ventas (id_cliente, fecha, total) VALUES (?, ?, ?)", (id_cliente, fecha, 0.0))
    id_venta = c.lastrowid
    total = 0.0
    while True:
        try:
            id_prod = int(input("Id producto a añadir (0 terminar): "))
        except ValueError:
            print("Id inválido.")
            continue
        if id_prod == 0:
            break
        try:
            cantidad = int(input("Cantidad: "))
        except ValueError:
            print("Cantidad inválida.")
            continue
        c.execute("SELECT precio, stock FROM productos WHERE id = ?", (id_prod,))
        prod = c.fetchone()
        if not prod:
            print("Producto no existe.")
            continue
        precio, stock = prod
        if stock < cantidad:
            print("Stock insuficiente.")
            continue
        subtotal = precio * cantidad
        total += subtotal
        c.execute("INSERT INTO detalle_venta (id_venta, id_producto, cantidad, subtotal) VALUES (?, ?, ?, ?)",
                  (id_venta, id_prod, cantidad, subtotal))
        c.execute("UPDATE productos SET stock = stock - ? WHERE id = ?", (cantidad, id_prod))
        conn.commit()
        print(f"Añadido producto {id_prod} x{cantidad} subtotal {subtotal}")
    c.execute("UPDATE ventas SET total = ? WHERE id = ?", (total, id_venta))
    conn.commit()
    conn.close()
    print(f"Venta registrada id {id_venta} total {total}")

def reporte_ventas_por_cliente():
    conn = conectar()
    c = conn.cursor()
    listar_tabla("clientes")
    try:
        id_cli = int(input("Id cliente para reporte: "))
    except ValueError:
        print("Id inválido.")
        conn.close()
        return
    c.execute("SELECT v.id, v.fecha, v.total FROM ventas v WHERE v.id_cliente = ? ORDER BY v.fecha DESC", (id_cli,))
    filas = c.fetchall()
    for f in filas:
        print(f)
    conn.close()

# -------------------------
# MÓDULO: SERVICIOS / RESERVAS
# -------------------------
def agregar_servicio_cli():
    nombre = input("Nombre servicio: ").strip()
    descripcion = input("Descripción: ").strip()
    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("Precio inválido.")
        return
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO servicios (nombre, descripcion, precio) VALUES (?, ?, ?)", (nombre, descripcion, precio))
    conn.commit()
    conn.close()
    print("Servicio agregado.")

def listar_servicios_cli():
    listar_tabla("servicios")

def registrar_reserva_cli():
    listar_servicios_cli()
    try:
        id_serv = int(input("Id servicio: "))
    except ValueError:
        print("Id inválido.")
        return
    id_usuario = input("Id usuario (opcional): ").strip() or None
    fecha = input("Fecha (YYYY-MM-DD): ").strip()
    hora = input("Hora (HH:MM): ").strip()
    estado = "pendiente"
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO reservas (id_usuario, id_servicio, fecha, hora, estado) VALUES (?, ?, ?, ?, ?)",
              (id_usuario, id_serv, fecha, hora, estado))
    conn.commit()
    conn.close()
    print("Reserva registrada.")

def listar_reservas_por_fecha():
    fecha = input("Fecha a listar (YYYY-MM-DD): ").strip()
    conn = conectar()
    c = conn.cursor()
    c.execute("""
    SELECT r.id, r.fecha, r.hora, r.estado, s.nombre as servicio, u.nombre as usuario
    FROM reservas r
    LEFT JOIN servicios s ON r.id_servicio = s.id
    LEFT JOIN usuarios u ON r.id_usuario = u.id
    WHERE r.fecha = ?
    """, (fecha,))
    filas = c.fetchall()
    for f in filas:
        print(f)
    conn.close()

# -------------------------
# MÓDULO: ASISTENCIAS
# -------------------------
def agregar_materia_cli():
    nombre = input("Nombre materia: ").strip()
    docente = input("Docente: ").strip()
    grupo = input("Grupo: ").strip()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO materias (nombre, docente, grupo) VALUES (?, ?, ?)", (nombre, docente, grupo))
    conn.commit()
    conn.close()
    print("Materia agregada.")

def agregar_estudiante_cli():
    nombre = input("Nombre estudiante: ").strip()
    carrera = input("Carrera: ").strip()
    correo = input("Correo: ").strip()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO estudiantes (nombre, carrera, correo) VALUES (?, ?, ?)", (nombre, carrera, correo))
    conn.commit()
    conn.close()
    print("Estudiante agregado.")

def registrar_asistencia_cli():
    listar_tabla("materias")
    try:
        id_mat = int(input("Id materia: "))
    except ValueError:
        print("Id inválido.")
        return
    listar_tabla("estudiantes")
    try:
        id_est = int(input("Id estudiante: "))
    except ValueError:
        print("Id inválido.")
        return
    fecha = input("Fecha (YYYY-MM-DD vacío=hoY): ").strip() or date.today().isoformat()
    presente = input("Presente? (s/n): ").strip().lower() == "s"
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO asistencias (id_materia, id_estudiante, fecha, presente) VALUES (?, ?, ?, ?)",
              (id_mat, id_est, fecha, 1 if presente else 0))
    conn.commit()
    conn.close()
    print("Asistencia registrada.")

def estadisticas_asistencia():
    conn = conectar()
    c = conn.cursor()
    c.execute("""
    SELECT m.nombre as materia, COUNT(a.id) as total_registros,
           SUM(a.presente) as presentados
    FROM asistencias a
    JOIN materias m ON a.id_materia = m.id
    GROUP BY m.id
    """)
    filas = c.fetchall()
    for f in filas:
        materia, total, presentados = f
        print(f"{materia}: registros {total}, presentes {presentados}")
    conn.close()

# -------------------------
# MÓDULO: PACIENTES / CONSULTAS
# -------------------------
def registrar_paciente_cli():
    nombre = input("Nombre paciente: ").strip()
    try:
        edad = int(input("Edad: "))
    except ValueError:
        edad = None
    sexo = input("Sexo: ").strip()
    telefono = input("Teléfono: ").strip()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO pacientes (nombre, edad, sexo, telefono) VALUES (?, ?, ?, ?)",
              (nombre, edad, sexo, telefono))
    conn.commit()
    conn.close()
    print("Paciente registrado.")

def listar_pacientes_cli():
    listar_tabla("pacientes")

def registrar_consulta_cli():
    listar_tabla("pacientes")
    try:
        id_pat = int(input("Id paciente: "))
    except ValueError:
        print("Id inválido."); return
    listar_tabla("medicos")
    id_med = input("Id médico (si no existe ingrese 0): ").strip()
    conn = conectar()
    c = conn.cursor()
    if id_med == "0" or id_med == "":
        nombre_med = input("Nombre médico: ").strip()
        especialidad = input("Especialidad: ").strip()
        c.execute("INSERT INTO medicos (nombre, especialidad) VALUES (?, ?)", (nombre_med, especialidad))
        id_med = c.lastrowid
    else:
        try:
            id_med = int(id_med)
        except ValueError:
            print("Id inválido.")
            conn.close()
            return
    fecha = input("Fecha (YYYY-MM-DD vacío=hoY): ").strip() or date.today().isoformat()
    diagnostico = input("Diagnóstico: ").strip()
    c.execute("INSERT INTO consultas (id_paciente, id_medico, fecha, diagnostico) VALUES (?, ?, ?, ?)",
              (id_pat, id_med, fecha, diagnostico))
    conn.commit()
    conn.close()
    print("Consulta registrada.")

# -------------------------
# MÓDULO: PAQUETES / TURISMO
# -------------------------
def agregar_paquete_cli():
    destino = input("Destino: ").strip()
    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("Precio inválido."); return
    duracion = input("Duración (ej. 3 días): ").strip()
    descripcion = input("Descripción: ").strip()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO paquetes (destino, precio, duracion, descripcion) VALUES (?, ?, ?, ?)",
              (destino, precio, duracion, descripcion))
    conn.commit()
    conn.close()
    print("Paquete agregado.")

def reservar_paquete_cli():
    listar_tabla("paquetes")
    try:
        id_paquete = int(input("Id paquete: "))
    except ValueError:
        print("Id inválido."); return
    listar_tabla("clientes")
    try:
        id_cliente = int(input("Id cliente: "))
    except ValueError:
        print("Id inválido."); return
    fecha_res = input("Fecha reserva (YYYY-MM-DD): ").strip() or date.today().isoformat()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO reservas_paquete (id_paquete, id_cliente, fecha_reserva) VALUES (?, ?, ?)",
              (id_paquete, id_cliente, fecha_res))
    conn.commit()
    conn.close()
    print("Reserva de paquete registrada.")

def ventas_por_destino():
    conn = conectar()
    c = conn.cursor()
    c.execute("""
    SELECT p.destino, COUNT(rp.id) as cantidad_reservas, SUM(p.precio) as total_est
    FROM paquetes p
    LEFT JOIN reservas_paquete rp ON rp.id_paquete = p.id
    GROUP BY p.id
    """)
    filas = c.fetchall()
    for f in filas:
        print(f)
    conn.close()

# -------------------------
# MÓDULO: BLOG
# -------------------------
def agregar_categoria_cli():
    nombre = input("Nombre categoría: ").strip()
    descripcion = input("Descripción: ").strip()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO categorias (nombre, descripcion) VALUES (?, ?)", (nombre, descripcion))
    conn.commit()
    conn.close()
    print("Categoría añadida.")

def publicar_articulo_cli():
    titulo = input("Título: ").strip()
    contenido = input("Contenido (texto): ").strip()
    listar_tabla("usuarios")
    try:
        id_usuario = int(input("Id autor (usuario): "))
    except ValueError:
        print("Id inválido."); return
    listar_tabla("categorias")
    try:
        id_categoria = int(input("Id categoría: "))
    except ValueError:
        print("Id inválido."); return
    fecha = date.today().isoformat()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO articulos (titulo, contenido, id_usuario, id_categoria, fecha) VALUES (?, ?, ?, ?, ?)",
              (titulo, contenido, id_usuario, id_categoria, fecha))
    conn.commit()
    conn.close()
    print("Artículo publicado.")

def ultimos_articulos_cli(n=5):
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT a.id, a.titulo, u.nombre as autor, c.nombre as categoria, a.fecha FROM articulos a LEFT JOIN usuarios u ON a.id_usuario = u.id LEFT JOIN categorias c ON a.id_categoria = c.id ORDER BY a.fecha DESC LIMIT ?", (n,))
    filas = c.fetchall()
    for f in filas:
        print(f)
    conn.close()

# -------------------------
# MÓDULO: INVENTARIO EQUIPOS
# -------------------------
def agregar_equipo_cli():
    nombre = input("Nombre equipo: ").strip()
    estado = input("Estado (nuevo/bueno/malo): ").strip()
    ubicacion = input("Ubicación: ").strip()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO equipos (nombre, estado, ubicacion) VALUES (?, ?, ?)", (nombre, estado, ubicacion))
    conn.commit()
    conn.close()
    print("Equipo agregado.")

def prestar_equipo_cli():
    listar_tabla("equipos")
    try:
        id_equipo = int(input("Id equipo: "))
    except ValueError:
        print("Id inválido."); return
    id_usuario = input("Id usuario: ").strip() or None
    fecha_prest = date.today().isoformat()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO prestamos_equipos (id_equipo, id_usuario, fecha_prestamo, fecha_devolucion) VALUES (?, ?, ?, ?)",
              (id_equipo, id_usuario, fecha_prest, None))
    conn.commit()
    conn.close()
    print("Préstamo registrado.")

def alertas_equipos_no_devueltos():
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT pe.id, e.nombre, u.nombre, pe.fecha_prestamo FROM prestamos_equipos pe LEFT JOIN equipos e ON pe.id_equipo = e.id LEFT JOIN usuarios u ON pe.id_usuario = u.id WHERE pe.fecha_devolucion IS NULL")
    filas = c.fetchall()
    for f in filas:
        print(f)
    conn.close()

# -------------------------
# MÓDULO: BIBLIOTECA
# -------------------------
def agregar_libro_cli():
    titulo = input("Título libro: ").strip()
    autor = input("Autor: ").strip()
    try:
        anio = int(input("Año: "))
    except ValueError:
        anio = None
    disponible = 1
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO libros (titulo, autor, año, disponible) VALUES (?, ?, ?, ?)", (titulo, autor, anio, disponible))
    conn.commit()
    conn.close()
    print("Libro agregado.")

def prestar_libro_cli():
    listar_tabla("libros")
    try:
        id_lib = int(input("Id libro: "))
    except ValueError:
        print("Id inválido."); return
    id_usuario = input("Id usuario: ").strip() or None
    fecha_prestamo = date.today().isoformat()
    conn = conectar()
    c = conn.cursor()
    # comprobar disponible
    c.execute("SELECT disponible FROM libros WHERE id = ?", (id_lib,))
    row = c.fetchone()
    if not row:
        print("Libro no encontrado.")
        conn.close()
        return
    if row[0] == 0:
        print("Libro no disponible.")
        conn.close()
        return
    c.execute("INSERT INTO prestamos (id_libro, id_usuario, fecha_prestamo, fecha_devolucion) VALUES (?, ?, ?, ?)",
              (id_lib, id_usuario, fecha_prestamo, None))
    c.execute("UPDATE libros SET disponible = 0 WHERE id = ?", (id_lib,))
    conn.commit()
    conn.close()
    print("Préstamo de libro registrado.")

def devolver_libro_cli():
    listar_tabla("prestamos")
    try:
        id_prest = int(input("Id préstamo a cerrar: "))
    except ValueError:
        print("Id inválido."); return
    fecha_dev = date.today().isoformat()
    conn = conectar()
    c = conn.cursor()
    # obtener id_libro
    c.execute("SELECT id_libro FROM prestamos WHERE id = ?", (id_prest,))
    row = c.fetchone()
    if not row:
        print("Préstamo no encontrado.")
        conn.close()
        return
    id_lib = row[0]
    c.execute("UPDATE prestamos SET fecha_devolucion = ? WHERE id = ?", (fecha_dev, id_prest))
    c.execute("UPDATE libros SET disponible = 1 WHERE id = ?", (id_lib,))
    conn.commit()
    conn.close()
    print("Libro devuelto y registro actualizado.")

# -------------------------
# MÓDULO: RECLAMOS / SOPORTE
# -------------------------
def registrar_reclamo_cli():
    id_usuario = input("Id usuario (opcional): ").strip() or None
    asunto = input("Asunto: ").strip()
    descripcion = input("Descripción: ").strip()
    fecha = datetime.utcnow().isoformat()
    estado = "pendiente"
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO reclamos (id_usuario, asunto, descripcion, fecha, estado) VALUES (?, ?, ?, ?, ?)",
              (id_usuario, asunto, descripcion, fecha, estado))
    conn.commit()
    conn.close()
    print("Reclamo registrado.")

def responder_reclamo_cli():
    listar_tabla("reclamos")
    try:
        id_rec = int(input("Id reclamo a responder: "))
    except ValueError:
        print("Id inválido."); return
    contenido = input("Contenido respuesta: ").strip()
    fecha = datetime.utcnow().isoformat()
    conn = conectar()
    c = conn.cursor()
    c.execute("INSERT INTO respuestas_reclamo (id_reclamo, contenido, fecha_respuesta) VALUES (?, ?, ?)",
              (id_rec, contenido, fecha))
    c.execute("UPDATE reclamos SET estado = ? WHERE id = ?", ("resuelto", id_rec))
    conn.commit()
    conn.close()
    print("Respuesta registrada y reclamo marcado como resuelto.")

# -------------------------
# MENÚ PRINCIPAL Y SUBMENÚS
# -------------------------
def menu_encuestas():
    while True:
        print("\n--- Encuestas ---")
        print("1. Crear encuesta")
        print("2. Listar encuestas")
        print("3. Agregar pregunta")
        print("4. Responder pregunta")
        print("5. Mostrar promedios por pregunta")
        print("6. Exportar respuestas a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            crear_encuesta()
        elif opt == "2":
            listar_encuestas_cli()
        elif opt == "3":
            agregar_pregunta_cli()
        elif opt == "4":
            responder_pregunta_cli()
        elif opt == "5":
            promedios_por_pregunta()
        elif opt == "6":
            exportar_tabla_csv("respuestas")
        elif opt == "0":
            break

def menu_ventas():
    while True:
        print("\n--- Ventas / Productos ---")
        print("1. Agregar producto")
        print("2. Listar productos")
        print("3. Registrar venta")
        print("4. Reporte ventas por cliente")
        print("5. Exportar ventas a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            agregar_producto_cli()
        elif opt == "2":
            listar_productos_cli()
        elif opt == "3":
            registrar_venta_cli()
        elif opt == "4":
            reporte_ventas_por_cliente()
        elif opt == "5":
            exportar_tabla_csv("ventas")
        elif opt == "0":
            break

def menu_reservas():
    while True:
        print("\n--- Servicios / Reservas ---")
        print("1. Agregar servicio")
        print("2. Listar servicios")
        print("3. Registrar reserva")
        print("4. Listar reservas por fecha")
        print("5. Exportar reservas a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            agregar_servicio_cli()
        elif opt == "2":
            listar_servicios_cli()
        elif opt == "3":
            registrar_reserva_cli()
        elif opt == "4":
            listar_reservas_por_fecha()
        elif opt == "5":
            exportar_tabla_csv("reservas")
        elif opt == "0":
            break

def menu_asistencias():
    while True:
        print("\n--- Asistencias ---")
        print("1. Agregar materia")
        print("2. Agregar estudiante")
        print("3. Registrar asistencia")
        print("4. Estadísticas de asistencia")
        print("5. Exportar asistencias a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            agregar_materia_cli()
        elif opt == "2":
            agregar_estudiante_cli()
        elif opt == "3":
            registrar_asistencia_cli()
        elif opt == "4":
            estadisticas_asistencia()
        elif opt == "5":
            exportar_tabla_csv("asistencias")
        elif opt == "0":
            break

def menu_pacientes():
    while True:
        print("\n--- Pacientes / Consultas ---")
        print("1. Registrar paciente")
        print("2. Listar pacientes")
        print("3. Registrar consulta")
        print("4. Exportar consultas a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            registrar_paciente_cli()
        elif opt == "2":
            listar_pacientes_cli()
        elif opt == "3":
            registrar_consulta_cli()
        elif opt == "4":
            exportar_tabla_csv("consultas")
        elif opt == "0":
            break

def menu_paquetes():
    while True:
        print("\n--- Paquetes / Tours ---")
        print("1. Agregar paquete")
        print("2. Reservar paquete")
        print("3. Ventas por destino")
        print("4. Exportar reservas_paquete a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            agregar_paquete_cli()
        elif opt == "2":
            reservar_paquete_cli()
        elif opt == "3":
            ventas_por_destino()
        elif opt == "4":
            exportar_tabla_csv("reservas_paquete")
        elif opt == "0":
            break

def menu_blog():
    while True:
        print("\n--- Blog / Noticias ---")
        print("1. Agregar categoría")
        print("2. Publicar artículo")
        print("3. Mostrar últimos 5 artículos")
        print("4. Exportar articulos a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            agregar_categoria_cli()
        elif opt == "2":
            publicar_articulo_cli()
        elif opt == "3":
            ultimos_articulos_cli()
        elif opt == "4":
            exportar_tabla_csv("articulos")
        elif opt == "0":
            break

def menu_inventario():
    while True:
        print("\n--- Inventario Equipos ---")
        print("1. Agregar equipo")
        print("2. Prestar equipo")
        print("3. Alertas: equipos no devueltos")
        print("4. Exportar prestamos_equipos a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            agregar_equipo_cli()
        elif opt == "2":
            prestar_equipo_cli()
        elif opt == "3":
            alertas_equipos_no_devueltos()
        elif opt == "4":
            exportar_tabla_csv("prestamos_equipos")
        elif opt == "0":
            break

def menu_biblioteca():
    while True:
        print("\n--- Biblioteca ---")
        print("1. Agregar libro")
        print("2. Prestar libro")
        print("3. Devolver libro")
        print("4. Exportar prestamos a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            agregar_libro_cli()
        elif opt == "2":
            prestar_libro_cli()
        elif opt == "3":
            devolver_libro_cli()
        elif opt == "4":
            exportar_tabla_csv("prestamos")
        elif opt == "0":
            break

def menu_reclamos():
    while True:
        print("\n--- Reclamos / Soporte ---")
        print("1. Registrar reclamo")
        print("2. Listar reclamos")
        print("3. Responder reclamo")
        print("4. Exportar reclamos a CSV")
        print("0. Volver")
        opt = input("Opción: ").strip()
        if opt == "1":
            registrar_reclamo_cli()
        elif opt == "2":
            listar_tabla("reclamos")
        elif opt == "3":
            responder_reclamo_cli()
        elif opt == "4":
            exportar_tabla_csv("reclamos")
        elif opt == "0":
            break

# -------------------------
# MENÚ PRINCIPAL
# -------------------------
def menu_principal():
    crear_tablas_y_datos()
    while True:
        print("\n======== SISTEMA INTEGRADO (SQLite CLI) ========")
        print("1. Encuestas")
        print("2. Ventas / Productos")
        print("3. Servicios / Reservas")
        print("4. Asistencias")
        print("5. Pacientes / Consultas")
        print("6. Paquetes / Tours")
        print("7. Blog / Noticias")
        print("8. Inventario de Equipos")
        print("9. Biblioteca")
        print("10. Reclamos / Soporte")
        print("E. Exportar tabla a CSV (nombre tabla)")
        print("R. Recrear base (ELIMINA base.db y restablece esquema)")
        print("Q. Salir")
        opcion = input("Seleccione opción: ").strip().upper()
        if opcion == "1":
            menu_encuestas()
        elif opcion == "2":
            menu_ventas()
        elif opcion == "3":
            menu_reservas()
        elif opcion == "4":
            menu_asistencias()
        elif opcion == "5":
            menu_pacientes()
        elif opcion == "6":
            menu_paquetes()
        elif opcion == "7":
            menu_blog()
        elif opcion == "8":
            menu_inventario()
        elif opcion == "9":
            menu_biblioteca()
        elif opcion == "10":
            menu_reclamos()
        elif opcion == "E":
            tabla = input("Nombre de tabla a exportar: ").strip()
            exportar_tabla_csv(tabla)
        elif opcion == "R":
            confirm = input("CONFIRMA eliminar base.db y recrear el esquema? Esto BORRA datos. (s/n): ").strip().lower()
            if confirm == "s":
                recrear_base()
            else:
                print("Operación cancelada.")
        elif opcion == "Q":
            print("Saliendo.")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    try:
        menu_principal()
    except sqlite3.OperationalError as e:
        print("Error operativo SQLite:", e)
        print("Si el error se debe a esquema antiguo, ejecute el programa y seleccione 'R' para recrear la base.")
    except KeyboardInterrupt:
        print("\nInterrumpido por usuario. Saliendo.")

# Crear .gitignore
echo "*.db" > .gitignore
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore
echo "venv/" >> .gitignore
