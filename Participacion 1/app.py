import sqlite3

conn = sqlite3.connect("participacion.db")

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS cursosjc(
    id INTEGER PRIMARY KEY, 
    descripcion TEXT NOT NULL,
    horas INTEGER NOT NULL
    )
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS estudiantesjc( 
    id INTEGER PRIMARY KEY, 
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    fecha_nacimiento DATE NOT NULL
    )
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS inscripcionesjc( 
    id INTEGER PRIMARY KEY, 
    fecha TEXT NOT NULL,
    curso_id INTEGER NOT NULL,
    estudiante_id INTEGER NOT NULL,
    FOREIGN KEY (curso_id) REFERENCES cursosjc(id),
    FOREIGN KEY (estudiante_id) REFERENCES estudiantesjc(id)
    )
    """
)

conn.execute(
    """
    INSERT INTO inscripcionesjc (fecha,estudiante_id,curso_id)
    VALUES ('2024-11-30',1,1)
    """
)
conn.commit()

#conn.execute(
#    """
#    INSERT INTO cursosjc (descripcion,horas)
#    VALUES ('J esta aprendiendo',90)
#    """
#)

#conn.execute(
#    """
#    INSERT INTO estudiantesjc (
#    nombre, apellido, fecha_nacimiento)
#    VALUES ('Jhonatan','Callata','2004-7-9')
#    """
#)
#conn.commit()
print("\nCURSOSJC")
cursor = conn.execute("SELECT * FROM cursosjc")
for row in cursor:
    print(row)

print("\nestudiantesjc")
cursor = conn.execute("SELECT * FROM estudiantesjc")
for fila in cursor:
    print(fila)

print("\ninscripcionesjc")
cursor = conn.execute("SELECT * FROM inscripcionesjc")
for fila in cursor:
    print(fila)

