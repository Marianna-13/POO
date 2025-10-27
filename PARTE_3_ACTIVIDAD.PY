class Usuario:
    def __init__(self, id_usuario, nombre, apellido, correo, contraseña, tipo_usuario):
        #ATRIBUTOS
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.contraseña = contraseña
        self.tipo_usuario = tipo_usuario

    def mostrar_informacion(self):
        print(f"ID: {self.id_usuario}")    #MOSTRAR INFORMACION GENERAL, ESSTO SERA HEREDADO POR ESTUDIANTE Y PROFESOR
        print(f"Nombre: {self.nombre}")
        print(f"Correo: {self.correo}")
        print(f"Tipo de usuario: {self.tipo_usuario}")

class Estudiante(Usuario):  #HERENCIA DEL USUARIO
    def __init__(self, id_usuario, nombre, apellido, correo, contraseña, tipo_usuario):
         super().__init__(id_usuario, nombre, apellido, correo, contraseña, tipo_usuario)
         self.inscripciones = [] #Lista de inscripcion
        
    def inscribirse(self, curso): #INSCRIBE AL ESTUDIANTE A UN CURSO. CREA UN OBJETO INSCRIPCION Y LO GUARDA. AÑADE EL ESTUDIANTE A LA LISTA DE ESTUDIANTES DEL CURSO.
        inscripcion = Inscripcion(len(self.inscripciones)+1, self, curso)
        self.inscripciones.append(inscripcion)
        curso.agregar_estudiantes(self)
        return inscripcion

    def mostrar_progreso(self):  #MUESRA EL PROGRESO Y CALIFICACION DE LOS CURSOS A LOS QUE ESTAINSCRITO EL ESTUDIANTE.
        if not self.inscripciones:
            print(f"{self.nombre} {self.apellido} no tiene cursos inscritos.")
            return
        print(f"Progreso de {self.nombre} {self.apellido}:")
        for inscripcion in self.inscripciones:
            calif = inscripcion.calificacion if inscripcion.calificacion is not None else "Sin calificar"
            print(f"- {inscripcion.curso.titulo}: {inscripcion.progreso}% completado, Calificación: {calif}")
    
    def lista_cursos(self):  #DEVUELVE UNA LISTA CON LOS TITULOS DE LOS QUE ESTA INSCRITO EL USUARIO. POLIMORFISMO
        return [curso.titulo for curso in self.cursos_inscritos] #sirve para mostar todos los nombres de los cursos a los que es usuario (estudiaante) esta inscrito.

class Profesor(Usuario):  #HERENCIA DE USUARIO
    def __init__(self, id_usuario, nombre, apellido, correo, contraseña, tipo_usuario):
        super().__init__(id_usuario, nombre, apellido, correo, contraseña, tipo_usuario)
        self.cursos_creados = []

    def crear_curso(self, id_curso, titulo, descripcion):   #CREA UN CURSO NUEVO, LO AGREGA  A LA LISTA DE CURSOS CREADOS POR EL PROFESOR.
        curso = Curso(id_curso, titulo, descripcion, self)
        self.cursos_creados.append(curso)
        return curso 

class Curso:
    def __init__(self, id_curso, titulo, descripcion, profesor):
        self.id_curso = id_curso
        self.titulo = titulo
        self.descripcion = descripcion
        self.profesor = profesor
        self.lecciones = []   #LISTA DE LECCIONES DEL CURSO
        self.inscripciones = []  # LISTA DE ESTUDIANTES INSCRITOS
        self.inscripciones_obj = []  # LISTA DE ON¿BJETOS INSCRITOS

    def agregar_leccion(self, leccion):
        self.lecciones.append(leccion)

    def agregar_estudiantes(self, estudiante):
        self.inscripciones.append(estudiante)

    def agregar_inscripcion(self, inscripcion):
        self.inscripciones_obj.append(inscripcion)

    def mostrar_info(self):   #MUESTRA TODA LA INFORMACION DEL CURSO
        print(f"CURSO: {self.titulo}")
        print(f"ID: {self.id_curso}")
        print(f"DESCRIPCIÓN: {self.descripcion}")
        print(f"PROFESOR: {self.profesor.nombre} {self.profesor.apellido}")
        print("\nLecciones:")
        if self.lecciones:
            for leccion in self.lecciones:
                print(f"- {leccion.titulo} ({leccion.duracion} min)")
        else:
            print("No hay lecciones agregadas.")

        print("\nEstudiantes inscritos:")
        if self.inscripciones:
            for estudiante in self.inscripciones:
                print(f"- {estudiante.nombre} {estudiante.apellido}")
        else:
            print("No hay estudiantes inscritos.")

    def __str__(self):
        return f"CURSO: {self.titulo}, PROFESOR: {self.profesor.nombre} {self.profesor.apellido}"

    
class Leccion:
    def __init__(self, id_leccion, titulo, contenido, duracion, curso):
        self.id_leccion = id_leccion
        self.titulo = titulo
        self.contenido = contenido
        self.duracion = duracion
        self.curso = curso
        
    def __str__(self):
        return (f"{self.titulo} ({self.duracion}min)")

class Inscripcion:
    def __init__(self, id_inscripcion, estudiante, curso):
        self.id_inscripcion = id_inscripcion
        self.estudiante = estudiante
        self.curso = curso
        self.progreso = 0
        self.calificacion = None

        curso.agregar_inscripcion(self)  #GUARDA LA INSCRIPCION DEL CURSO 

    def actualizar_progreso(self, nuevo_progreso):
        if 0 <= nuevo_progreso <= 100:
            self.progreso = nuevo_progreso
        else:
            print("No has avanzado")
    
    def asignar_calificacion(self, nota):
        self.calificacion = nota

    def __str__(self):
        return (f"{self.estudiante.nombre} {self.estudiante.apellido}  INSCRITO EN {self.curso.titulo} PROGRESO {self.progreso}%")
        

#EJEMPLO DE USO
if __name__ == "__main__":
    # Crear profesor
    profe = Profesor(1, "Ana", "Torres", "ana@mail.com", "1234", "profesor")

    # Crear curso
    curso_python = profe.crear_curso(101, "Python Básico", "Aprende los fundamentos de Python")

    # Agregar lecciones al curso
    leccion1 = Leccion(1, "Introducción a Python", "Qué es Python y cómo usarlo", 15, curso_python)
    leccion2 = Leccion(2, "Variables y tipos de datos", "Conceptos fundamentales", 20, curso_python)

    curso_python.agregar_leccion(leccion1)
    curso_python.agregar_leccion(leccion2)

    # Crear estudiantes
    est1 = Estudiante(2, "Carlos", "Ruiz", "carlos@mail.com", "abcd", "estudiante")
    est2 = Estudiante(3, "Lucía", "Martínez", "lucia@mail.com", "xyz", "estudiante")

    # Inscribir estudiantes
    est1.inscribirse(curso_python)
    est2.inscribirse(curso_python)

    # Actualizar progreso y calificaciones
    est1.inscripciones[0].actualizar_progreso(80)
    est1.inscripciones[0].asignar_calificacion(9.5)

    est2.inscripciones[0].actualizar_progreso(50)
    est2.inscripciones[0].asignar_calificacion(8.0)

    # Mostrar toda la información
    curso_python.mostrar_info()
    est1.mostrar_progreso()
    est2.mostrar_progreso()