#include <iostream>
#include <string>
#include <vector>

using namespace std;

class Curso;
class Inscripcion;

class Usuario {
public:
    int id_usuario;
    string nombre;
    string apellido;
    string correo;
    string contrasena;
    string tipo_usuario;

    Usuario(int id, string nom, string ape, string cor, string pass, string tipo) {
        id_usuario = id;
        nombre = nom;
        apellido = ape;
        correo = cor;
        contrasena = pass;
        tipo_usuario = tipo;
    }

    virtual void mostrar_informacion() {
        cout << "ID: " << id_usuario << endl;
        cout << "Nombre: " << nombre << endl;
        cout << "Correo: " << correo << endl;
        cout << "Tipo de usuario: " << tipo_usuario << endl;
    }
};

class Estudiante : public Usuario {   //HERENCIA
public:
    vector<Inscripcion*> inscripciones;

    Estudiante(int id, string nom, string ape, string cor, string pass, string tipo) {
        id_usuario = id;
        nombre = nom;
        apellido = ape;
        correo = cor;
        contrasena = pass;
        tipo_usuario = tipo;
    }

    Inscripcion* inscribirse(Curso* curso);
    void mostrar_progreso();
};

class Profesor : public Usuario {  //HERENCIA
public:
    vector<Curso*> cursos_creados;

    Profesor(int id, string nom, string ape, string cor, string pass, string tipo) {
        id_usuario = id;
        nombre = nom;
        apellido = ape;
        correo = cor;
        contrasena = pass;
        tipo_usuario = tipo;
    }

    Curso* crear_curso(int id_curso, string titulo, string descripcion);
};

class Leccion {
public:
    int id_leccion;
    string titulo;
    string contenido;
    int duracion;
    Curso* curso;

    Leccion(int id, string t, string cont, int dur, Curso* c) {
        id_leccion = id;
        titulo = t;
        contenido = cont;
        duracion = dur;
        curso = c;
    }
};

class Curso {
public:
    int id_curso;
    string titulo;
    string descripcion;
    Profesor* profesor;
    vector<Leccion*> lecciones;
    vector<Estudiante*> inscripciones;
    vector<Inscripcion*> inscripciones_obj;

    Curso(int id, string t, string d, Profesor* prof) {
        id_curso = id;
        titulo = t;
        descripcion = d;
        profesor = prof;
    }

    void agregar_leccion(Leccion* leccion) {
        lecciones.push_back(leccion);
    }

    void agregar_estudiantes(Estudiante* estudiante) {
        inscripciones.push_back(estudiante);
    }

    void agregar_inscripcion(Inscripcion* inscripcion) {
        inscripciones_obj.push_back(inscripcion);
    }

    void mostrar_info() {   //POLIMOSRFISMO
        cout << "CURSO: " << titulo << endl;
        cout << "ID: " << id_curso << endl;
        cout << "DESCRIPCION: " << descripcion << endl;
        cout << "PROFESOR: " << profesor->nombre << " " << profesor->apellido << endl;

        cout << "\nLecciones:" << endl;
        if (lecciones.size() > 0) {
            for (unsigned int i = 0; i < lecciones.size(); i++) {
                cout << "- " << lecciones[i]->titulo << " (" << lecciones[i]->duracion << " min)" << endl;
            }
        } else {
            cout << "No hay lecciones agregadas." << endl;
        }

        cout << "\nEstudiantes inscritos:" << endl;
        if (inscripciones.size() > 0) {
            for (unsigned int i = 0; i < inscripciones.size(); i++) {
                cout << "- " << inscripciones[i]->nombre << " " << inscripciones[i]->apellido << endl;
            }
        } else {
            cout << "No hay estudiantes inscritos." << endl;
        }
    }
};

class Inscripcion {
public:
    int id_inscripcion;
    Estudiante* estudiante;
    Curso* curso;
    int progreso;
    double calificacion;

    Inscripcion(int id, Estudiante* est, Curso* c) {
        id_inscripcion = id;
        estudiante = est;
        curso = c;
        progreso = 0;
        calificacion = -1;
        curso->agregar_inscripcion(this);
    }

    void actualizar_progreso(int nuevo_progreso) {
        if (nuevo_progreso >= 0 && nuevo_progreso <= 100)
            progreso = nuevo_progreso;
        else
            cout << "No has avanzado" << endl;
    }

    void asignar_calificacion(double nota) {
        calificacion = nota;
    }
};

Inscripcion* Estudiante::inscribirse(Curso* curso) {
    Inscripcion* ins = new Inscripcion(inscripciones.size() + 1, this, curso);
    inscripciones.push_back(ins);
    curso->agregar_estudiantes(this);
    return ins;
}

void Estudiante::mostrar_progreso() {
    if (inscripciones.size() == 0) {
        cout << nombre << " " << apellido << " no tiene cursos inscritos." << endl;
        return;
    }
    cout << "Progreso de " << nombre << " " << apellido << ":" << endl;
    for (unsigned int i = 0; i < inscripciones.size(); i++) {
        string calif_str = (inscripciones[i]->calificacion >= 0) ? to_string(inscripciones[i]->calificacion) : "Sin calificar";
        cout << "- " << inscripciones[i]->curso->titulo << ": " << inscripciones[i]->progreso << "% completado, Calificacion: " << calif_str << endl;
    }
}

Curso* Profesor::crear_curso(int id_curso, string titulo, string descripcion) {
    Curso* curso = new Curso(id_curso, titulo, descripcion, this);
    cursos_creados.push_back(curso);
    return curso;
}


/*EJEMPLO DE USO*/
int main() {
    Profesor* profe = new Profesor(1, "Ana", "Torres", "ana@mail.com", "1234", "profesor");
    Curso* curso_python = profe->crear_curso(101, "Python Basico", "Aprende los fundamentos de Python");

    Leccion* leccion1 = new Leccion(1, "Introduccion a Python", "Que es Python y como usarlo", 15, curso_python);
    Leccion* leccion2 = new Leccion(2, "Variables y tipos de datos", "Conceptos fundamentales", 20, curso_python);

    curso_python->agregar_leccion(leccion1);
    curso_python->agregar_leccion(leccion2);

    Estudiante* est1 = new Estudiante(2, "Carlos", "Ruiz", "carlos@mail.com", "abcd", "estudiante");
    Estudiante* est2 = new Estudiante(3, "Lucia", "Martinez", "lucia@mail.com", "xyz", "estudiante");

    est1->inscribirse(curso_python);
    est2->inscribirse(curso_python);

    est1->inscripciones[0]->actualizar_progreso(80);
    est1->inscripciones[0]->asignar_calificacion(9.5);

    est2->inscripciones[0]->actualizar_progreso(50);
    est2->inscripciones[0]->asignar_calificacion(8.0);

    curso_python->mostrar_info();
    est1->mostrar_progreso();
    est2->mostrar_progreso();

    return 0;
}



/*PREGUNTAS*/
/*Las clases en C++ sirven para definir objetos con atributos y comportamientos, 
los métodos son las funciones que esos objetos pueden ejecutar, los constructores se usan para 
inicializarlos, y la herencia permite que unas clases aprovechen las características de otras*/

