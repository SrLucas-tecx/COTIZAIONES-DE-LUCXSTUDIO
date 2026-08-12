# cotizador_ropa.py
# Cotizador de prendas + DTF. No requiere librerias externas.

def dinero(x):
    return f"${x:,.2f} MXN"

def area_estampados(estampados):
    return sum(ancho * alto for ancho, alto in estampados)

def metros_por_area(area_total, ancho_rollo, largo_rollo, merma):
    area_rollo = ancho_rollo * largo_rollo
    return area_total * (1 + merma) / area_rollo

def pedir_numero(texto, minimo=0):
    while True:
        try:
            x = float(input(texto))
            if x < minimo:
                print(f"Debe ser >= {minimo}.")
                continue
            return x
        except ValueError:
            print("Escribe un numero valido.")

def pedir_entero(texto, minimo=1):
    while True:
        try:
            x = int(input(texto))
            if x < minimo:
                print(f"Debe ser un entero >= {minimo}.")
                continue
            return x
        except ValueError:
            print("Escribe un numero entero valido.")

def cotizar():
    print("\n" + "=" * 68)
    print("COTIZADOR DE PLAYERAS / SUDADERAS + DTF")
    print("=" * 68)

    costo_metro = pedir_numero("Costo del metro de DTF: $", 0)
    ancho_rollo = pedir_numero("Ancho del rollo en cm [ej. 58]: ", 1)
    largo_rollo = pedir_numero("Largo de referencia en cm [ej. 100]: ", 1)
    merma = pedir_numero("Merma y espacios en % [ej. 10]: ", 0) / 100

    tipos = pedir_entero("\nNumero de tipos de prenda/diseno: ", 1)

    resultados = []

    for i in range(1, tipos + 1):
        print(f"\n--- TIPO {i} ---")
        nombre = input("Nombre: ").strip() or f"Tipo {i}"
        cantidad = pedir_entero("Cantidad: ", 1)
        costo_prenda = pedir_numero("Costo de la prenda c/u: $", 0)
        precio = pedir_numero("Precio de venta c/u: $", 0)

        n_estampados = pedir_entero("Numero de estampados por prenda: ", 1)
        estampados = []

        for j in range(1, n_estampados + 1):
            print(f"Estampado {j}")
            ancho = pedir_numero("  Ancho en cm: ", 0.1)
            alto = pedir_numero("  Alto en cm: ", 0.1)
            estampados.append((ancho, alto))

        area_por_prenda = area_estampados(estampados)
        area_total = area_por_prenda * cantidad

        print("\nMetros de DTF:")
        print("1 = calcular por area")
        print("2 = introducir metros reales/presupuestados")
        opcion = input("Opcion: ").strip()

        if opcion == "2":
            metros = pedir_numero("Metros asignados a este tipo: ", 0)
        else:
            metros = metros_por_area(
                area_total, ancho_rollo, largo_rollo, merma
            )

        costo_dtf = metros * costo_metro
        costo_prendas = cantidad * costo_prenda
        costo_total = costo_prendas + costo_dtf
        venta_total = cantidad * precio
        ganancia = venta_total - costo_total

        resultados.append({
            "nombre": nombre,
            "cantidad": cantidad,
            "costo_prendas": costo_prendas,
            "area_total": area_total,
            "metros": metros,
            "costo_dtf": costo_dtf,
            "costo_total": costo_total,
            "venta_total": venta_total,
            "ganancia": ganancia,
        })

    descuento = pedir_numero(
        "\nDescuento total al cliente [0 si no hay]: $", 0
    )

    costo_total = sum(r["costo_total"] for r in resultados)
    venta_bruta = sum(r["venta_total"] for r in resultados)
    precio_final = venta_bruta - descuento
    ganancia_final = precio_final - costo_total
    margen = ganancia_final / precio_final * 100 if precio_final else 0
    metros_total = sum(r["metros"] for r in resultados)

    print("\n" + "=" * 68)
    print("RESULTADO")
    print("=" * 68)

    for r in resultados:
        print(f"\n{r['nombre']}")
        print(f"  Cantidad:              {r['cantidad']}")
        print(f"  Area total DTF:        {r['area_total']:,.2f} cm2")
        print(f"  DTF:                   {r['metros']:.2f} m")
        print(f"  Costo DTF:             {dinero(r['costo_dtf'])}")
        print(f"  Costo prendas:         {dinero(r['costo_prendas'])}")
        print(f"  Costo total:           {dinero(r['costo_total'])}")
        print(f"  Venta:                 {dinero(r['venta_total'])}")
        print(f"  Ganancia:              {dinero(r['ganancia'])}")

    print("\n" + "-" * 68)
    print(f"METROS DTF TOTALES:      {metros_total:.2f} m")
    print(f"COSTO TOTAL:             {dinero(costo_total)}")
    print(f"VENTA ANTES DESCUENTO:   {dinero(venta_bruta)}")
    print(f"DESCUENTO:               {dinero(descuento)}")
    print(f"PRECIO FINAL:            {dinero(precio_final)}")
    print(f"GANANCIA FINAL:          {dinero(ganancia_final)}")
    print(f"MARGEN SOBRE VENTA:      {margen:.2f}%")
    print("=" * 68)

if __name__ == "__main__":
    cotizar()
