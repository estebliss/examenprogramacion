while True:
    try:
        cantidadCotizaciones = int(input("Ingrese cantidad de cotizaciones: "))
        if cantidadCotizaciones > 0:
            break
        else:
            print("¡Error! Ingrese un número entero positivo.")
    except ValueError:
        print("¡Error! Ingrese un número entero positivo.")

sociosVip = 0
sociosRegulares = 0
montoTotalCotizado = 0

for i in range(1, cantidadCotizaciones + 1):
    print(f"--- Cotización {i} ---")
    
    while True:
        codigoSocio = input("Ingrese código del socio: ")
        tieneEspacio = False
        tieneNumero = False
        
        for caracter in codigoSocio:
            if caracter == " ":
                tieneEspacio = True
            if caracter.isdigit():
                tieneNumero = True
                
        if len(codigoSocio) >= 6 and not tieneEspacio and tieneNumero:
            break
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
            
    while True:
        plan = input("Ingrese plan (A, B o C): ").upper()
        if plan == "A" or plan == "B" or plan == "C":
            break
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
            
    while True:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if 1 <= meses <= 12:
                break
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")
            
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
    
    if totalPagar >= 150000:
        clasificacion = "Socio VIP"
        sociosVip += 1
    else:
        clasificacion = "Socio Regular"
        sociosRegulares += 1
        
    montoTotalCotizado += totalPagar
    print(f"Total a pagar: ${totalPagar} - {clasificacion}")

print("=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {sociosVip}")
print(f"Socios regulares: {sociosRegulares}")
print(f"Monto total cotizado: ${montoTotalCotizado}")