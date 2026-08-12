class Prenda:
    def __init__(self, nombre, cantidad, costo_prenda, precio_venta, estampados):
        self.nombre = nombre
        self.cantidad = cantidad
        self.costo_prenda = costo_prenda
        self.precio_venta = precio_venta
        self.estampados = estampados  # lista de (ancho, alto)

    def area_total(self):
        return sum(ancho * alto for ancho, alto in self.estampados) * self.cantidad


class Cotizacion:
    def __init__(self, costo_metro, ancho_rollo, largo_rollo, merma, costo_rollo=0):
        self.costo_metro = costo_metro
        self.costo_rollo = costo_rollo
        self.ancho_rollo = ancho_rollo
        self.largo_rollo = largo_rollo
        self.merma = merma
        self.prendas = []

    def agregar_prenda(self, prenda):
        self.prendas.append(prenda)

    def calcular(self):
        resultados = []
        costo_total = 0
        venta_total = 0

        for p in self.prendas:
            area = p.area_total()
            metros = area * (1 + self.merma) / (self.ancho_rollo * self.largo_rollo)
            costo_dtf = metros * self.costo_metro
            costo_prendas = p.cantidad * p.costo_prenda
            costo = costo_prendas + costo_dtf
            venta = p.cantidad * p.precio_venta
            ganancia = venta - costo

            resultados.append({
                "nombre": p.nombre,
                "cantidad": p.cantidad,
                "area_total": area,
                "metros": metros,
                "costo_dtf": costo_dtf,
                "costo_prendas": costo_prendas,
                "costo_total": costo,
                "venta_total": venta,
                "ganancia": ganancia,
            })

            costo_total += costo
            venta_total += venta

        return resultados, costo_total, venta_total, venta_total - costo_total

