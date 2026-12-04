def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("====================================")

def leerOpcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")

def validarCodigo(codigo):
    if len(codigo) < 6:
        return False
    tieneNumero = False
    for caracter in codigo:
        if caracter == " ":
            return False
        if caracter.isdigit():
            tieneNumero = True
    return tieneNumero

def validarNombre(nombre):
    if nombre.strip() == "":
        return False
    return True

def validarPlan(plan):
    planMayus = plan.upper()
    if planMayus == "A" or planMayus == "B" or planMayus == "C":
        return True
    return False

def validarMeses(meses):
    if 1 <= meses <= 12:
        return True
    return False

def calcularTotal(plan, meses):
    if plan == "A":
        valorMensual = 40000
        matricula = 0
    elif plan == "B":
        valorMensual = 32000
        matricula = 10000
    else:
        valorMensual = 25000
        matricula = 10000
        
    subtotal = valorMensual * meses
    
    if meses >= 6:
        if plan == "A" or plan == "B":
            porcentaje = 20
        else:
            porcentaje = 12
    elif 3 <= meses < 6:
        if plan == "A" or plan == "B":
            porcentaje = 10
        else:
            porcentaje = 5
    else:
        porcentaje = 0
        
    descuento = subtotal * porcentaje // 100
    totalPagar = subtotal - descuento + matricula
    return totalPagar

def buscarSocio(lista, codigo):
    codigoBuscado = codigo.lower()
    for i in range(len(lista)):
        if lista[i]["codigo"].lower() == codigoBuscado:
            return i
    return -1

def registrarSocio(lista):
    while True:
        codigo = input("Ingrese código del socio: ")
        if validarCodigo(codigo):
            break
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
            
    if buscarSocio(lista, codigo) != -1:
        print(f"El código '{codigo}' ya se encuentra registrado.")
        return

    while True:
        nombre = input("Ingrese nombre del socio: ")
        if validarNombre(nombre):
            break
        else:
            print("¡Nombre inválido! No puede estar vacío.")
            
    while True:
        plan = input("Ingrese plan (A, B o C): ")
        if validarPlan(plan):
            plan = plan.upper()
            break
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
            
    while True:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarMeses(meses):
                break
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")
            
    total = calcularTotal(plan, meses)
    
    nuevoSocio = {
        "codigo": codigo,
        "nombre": nombre,
        "plan": plan,
        "meses": meses,
        "total": total,
        "vip": False
    }
    
    lista.append(nuevoSocio)
    print(f"Socio registrado con éxito. Total a pagar: ${total}")

def actualizarVip(lista):
    for socio in lista:
        if socio["total"] >= 150000:
            socio["vip"] = True
        else:
            socio["vip"] = False
    print("Estado VIP actualizado.")

def mostrarSocios(lista):
    if len(lista) == 0:
        print("No hay socios registrados.")
        return
        
    actualizarVip(lista)
    print("=== LISTA DE SOCIOS ===")
    for socio in lista:
        if socio["vip"]:
            estado = "VIP"
        else:
            estado = "REGULAR"
        print(f"Código: {socio['codigo']}")
        print(f"Nombre: {socio['nombre']}")
        print(f"Plan: {socio['plan']}")
        print(f"Meses: {socio['meses']}")
        print(f"Total pagado: ${socio['total']}")
        print(f"Estado: {estado}")
        print("*" * 40)

listaSocios = []
print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

while True:
    mostrarMenu()
    opcion = leerOpcion()
    
    if opcion == 1:
        registrarSocio(listaSocios)
    elif opcion == 2:
        codigoBuscar = input("Ingrese código a buscar: ")
        pos = buscarSocio(listaSocios, codigoBuscar)
        if pos != -1:
            socio = listaSocios[pos]
            print(f"Socio encontrado en la posición {pos}:")
            print(f"Código: {socio['codigo']} | Nombre: {socio['nombre']} | Plan: {socio['plan']} | Meses: {socio['meses']} | Total: ${socio['total']}")
        else:
            print(f"El socio con código '{codigoBuscar}' no se encuentra registrado.")
    elif opcion == 3:
        codigoEliminar = input("Ingrese código del socio a eliminar: ")
        pos = buscarSocio(listaSocios, codigoEliminar)
        if pos != -1:
            listaSocios.pop(pos)
            print("Socio eliminado correctamente.")
        else:
            print(f"El socio con código '{codigoEliminar}' no se encuentra registrado.")
    elif opcion == 4:
        actualizarVip(listaSocios)
    elif opcion == 5:
        mostrarSocios(listaSocios)
    elif opcion == 6:
        print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")
        break