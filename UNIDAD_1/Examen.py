class Libro:
    def __init__(self, titulo, autor, anio, codigo):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.codigo = codigo
        self.disponible = True

    def mostrar_info(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Año: {self.anio}, Código: {self.codigo}, Disponible: {self.disponible}"
    
    def marcar_como_prestado(self):
        print(f"El libro '{self.titulo}' se encuentra prestado.")
        self.disponible = False

    def marcar_como_disponible(self):
        print(f"El libro '{self.titulo}' se encuentra disponible.")
        self.disponible = True


class Usuario:
    def __init__(self, nombre, id_usuario, correo):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.correo = correo

    def mostrar_info(self):
        return f"Nombre: {self.nombre}, ID: {self.id_usuario}, Correo: {self.correo}"

    def solicitar_prestamo(self, libro):
        if libro.disponible:
            print(f"{self.nombre} ha solicitado el préstamo del libro '{libro.titulo}'.")
            libro.marcar_como_prestado()
        else:
            print(f"El libro '{libro.titulo}' no está disponible.")


class Estudiante(Usuario):
    def __init__(self, nombre, id_usuario, correo, carrera, semestre):
        super().__init__(nombre, id_usuario, correo)
        self.carrera = carrera
        self.semestre = semestre

    def mostrar_info(self):
        return (f"Nombre: {self.nombre}, ID: {self.id_usuario}, "
                f"Correo: {self.correo}, Carrera: {self.carrera}, Semestre: {self.semestre}")


class Profesor(Usuario):
    def __init__(self, nombre, id_usuario, correo, departamento, tipo_contrato):
        super().__init__(nombre, id_usuario, correo)
        self.departamento = departamento
        self.tipo_contrato = tipo_contrato

    def mostrar_info(self):
        return (f"Nombre: {self.nombre}, ID: {self.id_usuario}, "
                f"Correo: {self.correo}, Departamento: {self.departamento}, Contrato: {self.tipo_contrato}")

class Prestamo:
    def __init__(self, libro, usuario, fecha_prestamo, fecha_devolucion):
        self.libro = libro
        self.usuario = usuario
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = fecha_devolucion

    def registrar_prestamo(self):
        return (f"El libro '{self.libro.titulo}' fue prestado a {self.usuario.nombre} "
                f"el día {self.fecha_prestamo} y debe devolverse el {self.fecha_devolucion}.")

    def devolver_libro(self):
        self.libro.marcar_como_disponible()
        return f"El libro '{self.libro.titulo}' fue devuelto correctamente."

    
libro1 = Libro("1984", "George Orwell", 1949, "L001")
libro2 = Libro("Cien Años de Soledad", "Gabriel García Márquez", 1967, "L002")

usuario1 = Usuario("Ana López", "001", "ana@gmail.com")
usuario2 = Usuario("Luis Pérez", "002", "luis@gmail.com")

estudiante1 = Estudiante("Carlos Méndez", "001", "carlos@gmail.com", "Ingeniería", 5)
estudiante2 = Estudiante("María Torres", "002", "maria@gmail.com", "Arquitectura", 3)

profe1 = Profesor("José Ramos", "001", "jose@gmail.com", "Matemáticas", "Tiempo completo")
profe2 = Profesor("Laura Díaz", "002", "laura@gmail.com", "Literatura", "Medio tiempo")

print("\nInfo Libros")
print(libro1.mostrar_info())
print(libro2.mostrar_info())

usuarios = [usuario1, estudiante1, profe1]
for u in usuarios:
    print(u.mostrar_info())

print("\nPréstamo")
estudiante1.solicitar_prestamo(libro1)

prestamo1 = Prestamo(libro1, estudiante1, "2025-10-07", "2025-10-21")
print(prestamo1.registrar_prestamo())

profe1.solicitar_prestamo(libro1)

print("\nDevolver Libro")
print(prestamo1.devolver_libro())

print(libro1.mostrar_info())
