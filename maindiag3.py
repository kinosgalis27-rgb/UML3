from uml3 import *

libros = [Libro(100,"La sombra del viento",2001,True,"Carlos Ruiz Zafón","978-8408172178","Misterio"),
    Libro(110,"El nombre del viento",2007,True,"Patrick Rothfuss","978-8401352836","Fantasía"),
    Libro(120,"Ensayo sobre la ceguera",1995,True,"José Saramago","978-0156007757","Drama"),
    Libro(130,"El juego de Ender",1985,True,"Orson Scott Card","978-0812550702","Ciencia ficción"),
    Libro(140,"Ready Player One",2011,True,"Ernest Cline","978-0307887443","Ficción"),
    Libro(150,"El psicoanalista",2002,True,"John Katzenbach","978-8490700792","Suspenso"),
    Libro(160,"La ladrona de libros",2005,True,"Markus Zusak","978-0375842207","Drama"),
    Libro(170,"Los hombres que no amaban a las mujeres",2005,True,"Stieg Larsson","978-0307454546","Misterio"),
    Libro(180,"El marciano",2011,True,"Andy Weir","978-0804139021","Ciencia ficción"),
    Libro(190,"Maze Runner: Correr o morir",2009,True,"James Dashner","978-0385737951","Distopía")]

revistas = [Revista(200,"National Geographic",2023,True,120,"Mensual"),
    Revista(210,"Time",2024,True,85,"Semanal"),
    Revista(220,"Forbes",2023,True,200,"Mensual"),
    Revista(230,"Muy Interesante",2022,True,150,"Mensual"),
    Revista(240,"Scientific American",2023,True,98,"Mensual"),
    Revista(250,"Vogue",2024,True,300,"Mensual"),
    Revista(260,"PC Gamer",2023,True,75,"Mensual"),
    Revista(270,"Historia National Geographic",2022,True,60,"Mensual"),
    Revista(280,"Auto Bild",2023,True,45,"Quincenal"),
    Revista(290,"Rolling Stone",2024,True,130,"Mensual")]

materialdigital = [MaterialDigital(300,"Curso Python Básico",2023,True,"PDF","http://example.com/python.pdf",15.5),
    MaterialDigital(310,"Manual de Java",2022,True,"PDF","http://example.com/java.pdf",20.0),
    MaterialDigital(320,"Tutorial HTML",2021,True,"Video","http://example.com/html.mp4",150.3),
    MaterialDigital(330,"Guía CSS",2023,True,"PDF","http://example.com/css.pdf",10.2),
    MaterialDigital(340,"Curso JavaScript",2024,True,"Video","http://example.com/js.mp4",200.0),
    MaterialDigital(350,"Introducción a SQL",2022,True,"PDF","http://example.com/sql.pdf",18.7),
    MaterialDigital(360,"Curso de Redes",2023,True,"Video","http://example.com/redes.mp4",300.5),
    MaterialDigital(370,"Guía de Linux",2021,True,"PDF","http://example.com/linux.pdf",12.4),
    MaterialDigital(380,"Curso C++",2022,True,"Video","http://example.com/cpp.mp4",250.0),
    MaterialDigital(390,"Fundamentos de IA",2024,True,"PDF","http://example.com/ia.pdf",22.1)]


usuarios = [Usuario(2801,"Danna","dannapat28@gmail.com",3),
    Usuario(1111,"Carlos","carlos@gmail.com",5),
    Usuario(2222,"María","maria@gmail.com",2),
    Usuario(3333,"Luis","luis@gmail.com",4),
    Usuario(4444,"Sofía","sofia@gmail.com",3),
    Usuario(5555,"Jorge","jorge@gmail.com",5),
    Usuario(6666,"Laura","laura@gmail.com",2),
    Usuario(7777,"Pedro","pedro@gmail.com",4),
    Usuario(8888,"Elena","elena@gmail.com",3),
    Usuario(9999,"Diego","diego@gmail.com",5)]

bibliotecarios = [Bibliotecario(1504,"Jimmy","elprofemaschingon@gmail.com"),
    Bibliotecario(1010,"Lucía","lucia@gmail.com"),
    Bibliotecario(2020,"Miguel","miguel@gmail.com"),
    Bibliotecario(3030,"Patricia","patricia@gmail.com"),
    Bibliotecario(4040,"Ricardo","ricardo@gmail.com"),
    Bibliotecario(5050,"Fernanda","fernanda@gmail.com"),
    Bibliotecario(6060,"Raúl","raul@gmail.com"),
    Bibliotecario(7070,"Claudia","claudia@gmail.com"),
    Bibliotecario(8080,"Hugo","hugo@gmail.com"),
    Bibliotecario(9090,"Daniela","daniela@gmail.com")]

sucursales = [Sucursal(601,"Centro (Libros)"),
    Sucursal(602,"Norte (Revistas)"),
    Sucursal(603,"Sur (Material Digital)")]

sucursales[0].catloc = libros
sucursales[1].catloc = revistas
sucursales[2].catloc = materialdigital

catalogo_global = Catalogo(sucursales)

solicitudes_prestamo = []


while True:
    print("\n| ------- Sistema Biblioteca Digital ------- |")
    print("(1) Acceder como Usuario")
    print("(2) Acceder como Empleado")
    print("(0) Salir del sistema")
    op = input("Elige una opcion: ")

    if op == "1":
        while True:
            idp = int(input("\n(0) Volver\nIngresa tu ID (Ej:2801): "))
            if idp == 0:
                print("-- Regresando al menu principal... --")
                break

            us_act = None
            for u in usuarios:
                if u.idp == idp:
                    us_act = u
                    break

            if us_act:
                us_act.login()

                while True:
                    print("\n| ------- Menu Usuario ------- |")
                    print("(1) Ver informacion")
                    print("(2) Modificar datos")
                    print("(3) Revisar catalogo")
                    print("(4) Solicitar material")
                    print("(5) Consultar prestamos")
                    print("(6) Devolver material")
                    print("(0) Salir")
                    opu = input("Selecciona opcion: ")

                    if opu == "1":
                        us_act.Ver_dts()

                    elif opu == "2":
                        print("\n| ------- Actualizacion de datos ------- |")
                        n = input("Nombre nuevo: ")
                        e = input("Correo nuevo: ")
                        us_act.Act_prf(n,e)

                    elif opu == "3":
                        while True:
                            print("\n| ------- Catalogo ------- |")
                            print("(1) Buscar por autor")
                            print("(2) Ver por sucursal")
                            print("(0) Regresar")
                            bus = input("Opcion: ")

                            if bus == "1":
                                aut = input("Escribe el autor: ")
                                res = catalogo_global.bus_au(aut)
                                if res:
                                    for m in res:
                                        print(f"- {m.tl} | {m.ap} | ({'Disponible' if m.dis else 'No disponible'})")
                                else:
                                    print("--- No se encontro nada ---")
                                break

                            elif bus == "2":
                                print("\n| ------- Sucursales ------- |")
                                for i in range(len(sucursales)):
                                    print(f"({i}) {sucursales[i].nom}")

                                s_idsuc = int(input("Selecciona sucursal: "))
                                if s_idsuc < 0 or s_idsuc >= len(sucursales):
                                    print("| ----- Sucursal invalida ----- |")
                                    continue

                                print(f"\n| ----- Material en {sucursales[s_idsuc].nom} ----- |")
                                for m in sucursales[s_idsuc].catloc:
                                    print(f"- {m.tl} | {m.ap} | {'Disponible' if m.dis else 'No disponible'}")
                                break

                            elif bus == "0":
                                print("-- Regresando... --")
                                break

                            else:
                                print("| ----- Opcion invalida ----- |")

                    elif opu == "4":
                        tit = input("Titulo del material: ")
                        encontrado = None

                        for s in sucursales:
                            for m in s.catloc:
                                if m.tl.lower() == tit.lower():
                                    encontrado = m
                                    break
                            if encontrado:
                                break

                        if encontrado:
                            if encontrado.dis:
                                pres = Prestamo(len(solicitudes_prestamo)+1, "Hoy","Pendiente", us_act, encontrado)
                                solicitudes_prestamo.append(pres)
                                print("\n-- Solicitud enviada correctamente --")
                            else:
                                print("\n| ----- Material no disponible ---- |")
                        else:
                            print("\n -- Material no encontrado --")

                    elif opu == "5":
                        print("\n| ----- Prestamos aprobados ----- |")
                        if not us_act.lsa:
                            print("\n-- No tienes prestamos aun --")
                        else:
                            for p in us_act.lsa:
                                print(f"ID:{p.idprs} | {p.mat.tl} | Fecha: {p.fi}")

                        print("\n| ------- Tus solicitudes ------- |")
                        mis_solicitudes = [p for p in solicitudes_prestamo if p.us == us_act]

                        if not mis_solicitudes:
                            print("-- No tienes solicitudes pendientes --")
                        else:
                            for p in mis_solicitudes:
                                print(f"({p.idprs}) {p.mat.tl} | Estado: {p.estado}")

                    elif opu == "6":
                        if not us_act.lsa:
                            print("\n-- No hay prestamos para devolver --")
                        else:
                            for i in range(len(us_act.lsa)):
                                print(f"({i}) {us_act.lsa[i].mat.tl}")

                            sel = int(input("Selecciona el prestamo: "))
                            if sel < 0 or sel >= len(us_act.lsa):
                                print("| ----- Seleccion invalida ----- |")
                                continue

                            dias = int(input("Dias de retraso: "))
                            us_act.lsa[sel].devolver(dias)
                            us_act.lsa.pop(sel)

                    elif opu == "0":
                        print("-- Cerrando sesion... --")
                        us_act = "salir_total"
                        break

                    else:
                        print("| ----- Opcion invalida ----- |")

                if us_act == "salir_total":
                    break
            else:
                print("| ----- Usuario no encontrado ----- |")

    elif op == "2":
        while True:
            idp = int(input("\n(0) Volver\nID empleado: "))
            if idp == 0:
                print("-- Regresando al menu principal... --")
                break

            bib_act = None
            for b in bibliotecarios:
                if b.idp == idp:
                    bib_act = b
                    break

            if bib_act:
                bib_act.login()

                while True:
                    print("\n| ------ Menu Empleado ------- |")
                    print("(1) Ver informacion")
                    print("(2) Editar datos")
                    print("(3) Revisar solicitudes")
                    print("(4) Transferir material")
                    print("(0) Salir")
                    opb = input("Opcion: ")

                    if opb == "1":
                        bib_act.Ver_dts()

                    elif opb == "2":
                        n = input("Nuevo nombre: ")
                        e = input("Nuevo correo: ")
                        bib_act.Act_prf(n,e)

                    elif opb == "3":
                        if not solicitudes_prestamo:
                            print("-- No hay solicitudes pendientes --")
                        else:
                            for i in range(len(solicitudes_prestamo)):
                                p = solicitudes_prestamo[i]
                                print(f"({i}) Usuario: {p.us.nom} | Material: {p.mat.tl} | Estado: {p.estado}")

                            sel = int(input("Selecciona solicitud: "))
                            accion = input("(A)probar\n(R)rechazar\nOpcion: ").upper()

                            p_sel = solicitudes_prestamo[sel]

                            if accion == "A":
                                bib_act.gest_prest(p_sel.us, p_sel, solicitudes_prestamo)

                            elif accion == "R":
                                p_sel.estado = "Rechazado"
                                print("| ----- Prestamo rechazado ----- |")

                            else:
                                print("| ----- Opcion invalida ----- |")

                    elif opb == "4":
                        tit = input("Material a mover: ")
                        m_trans = None

                        for s in sucursales:
                            for m in s.catloc:
                                if m.tl.lower() == tit.lower():
                                    m_trans = m
                                    break
                            if m_trans:
                                break

                        if m_trans:
                            for i in range(len(sucursales)):
                                print(f"({i}) {sucursales[i].nom}")

                            dest = int(input("Destino: "))
                            if dest < 0 or dest >= len(sucursales):
                                print("| ----- Sucursal invalida ----- |")
                                continue

                            m_trans.dis = False
                            bib_act.tns_mat(m_trans, sucursales[dest])
                        else:
                            print("-- Material no encontrado --")

                    elif opb == "0":
                        print("-- Cerrando sesion... --")
                        break

                    else:
                        print("| ----- Opcion invalida ----- |")

            else:
                print("| ----- Empleado no encontrado ----- |")

    elif op == "0":
        print("Saliendo del sistema...")
        break

    else:
        print("| ----- Opcion invalida ----- |")