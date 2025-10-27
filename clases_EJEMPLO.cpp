//EJEMPLO DE C++
#include <iostream>
#include <string>
using namespace std;

// Clase base
class Animal {
public:
    string nombre;

    Animal(string n) {
        nombre = n;
    }

    virtual void hablar() {  // Método virtual para permitir polimorfismo
        cout << "El animal hace un sonido" << endl;
    }
};

// Clase derivada
class Perro : public Animal {
public:
    Perro(string n) : Animal(n) {}

    void hablar() {  // Sobrescribe el método de Animal
        cout << nombre << " dice: Guau!" << endl;
    }
};

class Gato : public Animal {
public:
    Gato(string n) : Animal(n) {}

    void hablar() {
        cout << nombre << " dice: Miau!" << endl;
    }
};

int main() {
    Animal* a1 = new Perro("Toby");
    Animal* a2 = new Gato("Luna");
    Animal* a3 = new Animal("Criatura");

    a1->hablar(); // Toby dice: Guau!
    a2->hablar(); // Luna dice: Miau!
    a3->hablar(); // El animal hace un sonido

    delete a1;
    delete a2;
    delete a3;

    return 0;
}
