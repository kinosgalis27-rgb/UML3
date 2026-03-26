class Material:
    def __init__(self, idm, titulo, anio, disp):
        self.idm = idm
        self.tl = titulo
        self.ap = anio
        self.dis = disp


class Libro(Material):
    def __init__(self, idm, titulo, anio, disp, autor, isbn, genero):
        super().__init__(idm, titulo, anio, disp)
        self.au = autor
        self.isbn = isbn
        self.gen = genero
class Revista(Material):
    def __init__(self, idm, titulo, anio, disp, edicion, periodicidad):
        super().__init__(idm, titulo, anio, disp)
        self.ed = edicion
        self.per = periodicidad


class MaterialDigital(Material):
    def __init__(self, idm, titulo, anio, disp, tipo, url, peso):
        super().__init__(idm, titulo, anio, disp)
        self.tipo = tipo
        self.url = url
        self.mb = peso

class Persona:
    def __init__(self, idp, nombre, correo):
        self.idp = idp
        self.nom = nombre
        self.eml = correo

    def login(self):
        print(f"\n--- Sesion iniciada con {self.nom} ---")

    def actualizar(self, n, c):
        self.nom = n
        self.eml = c
        print("Datos actualizados correctamnte")

    def ver(self):
        print("\n--- Tus datos ---")
        print("ID:", self.idp)
        print("Nombre:", self.nom)
        print("Correo:", self.eml)

class Usuario(Persona):
    def __init__(self, idp, nombre, correo, limite):
        super().__init__(idp, nombre, correo)
        self.lim = limite
        self.prestamos = []

    def agregar_prestamo(self, p):
        if len(self.prestamos) < self.lim:
            self.prestamos.append(p)
            print("Prestamo agregad")
            return True
        else:
            print("Ya llegaste al limite de prestamos")
            return False

class Bibliotecario(Persona):
    def aprobar(self, usuario, prestamo):
        if prestamo.mat.dis:
            if usuario.agregar_prestamo(prestamo):
                prestamo.mat.dis = False
        else:
            print("Material no disponible")

    def mover_material(self, mat, sucursal):
        sucursal.cat.append(mat)
        print(f"Se movio {mat.tl} a {sucursal.nom}")

class Sucursal:
    def __init__(self, ids, nombre):
        self.ids = ids
        self.nom = nombre
        self.cat = []

class Prestamo:
    def __init__(self, idp, fecha, estado, user, mat):
        self.id = idp
        self.fecha = fecha
        self.estado = estado
        self.us = user
        self.mat = mat

    def devolver(self, dias):
        if dias > 0:
            multa = dias * 10
            print(f"Tienes multa de ${multa}")
        else:
            print("Todo bien, sin multa")
        self.mat.dis = True

class Catalogo:
    def __init__(self, sucursales):
        self.sucs = sucursales

    def buscar_autor(self, nombre):
        res = []
        for s in self.sucs:
            for m in s.cat:
                if isinstance(m, Libro) and m.au == nombre:
                    res.append(m)
        return res
