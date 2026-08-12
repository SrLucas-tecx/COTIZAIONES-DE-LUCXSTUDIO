class Prenda:
    def __init__(self, nombre, cantidad, costo_prenda, precio_venta, estampados, tipo="estampado"):
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre de la prenda debe ser un texto válido.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0.")
        if costo_prenda < 0:
            raise ValueError("El costo de la prenda no puede ser negativo.")
        if precio_venta < 0:
            raise ValueError("El precio de venta no puede ser negativo.")
        if not estampados or not all(ancho > 0 and alto > 0 for ancho, alto in estampados):
            raise ValueError("Los estampados deben tener dimensiones positivas.")
        if tipo not in ["estampado", "sticker"]:
            raise ValueError("El tipo debe ser 'estampado' o 'sticker'.")

        self.nombre = nombre
        self.cantidad = cantidad
        self.costo_prenda = costo_prenda
        self.precio_venta = precio_venta
        self.estampados = estampados
        self.tipo = tipo

    def area_total(self):
        return sum(ancho * alto for ancho, alto in self.estampados) * self.cantidad


class Cotizacion:
    def __init__(self, costo_metro, metros_comprados=None, ancho_rollo=58, largo_rollo=100, merma=0):
        if costo_metro <= 0:
            raise ValueError("Debe especificar un costo válido por metro de DTF.")
        if metros_comprados is not None and metros_comprados <= 0:
            raise ValueError("Los metros comprados deben ser mayores que 0 si se especifican.")
        if ancho_rollo <= 0 or largo_rollo <= 0:
            raise ValueError("Las dimensiones del rollo deben ser positivas.")
        if merma < 0:
            raise ValueError("La merma no puede ser negativa.")

        self.costo_metro = costo_metro
        self.metros_comprados = metros_comprados  # opcional
        self.ancho_rollo = ancho_rollo
        self.largo_rollo = largo_rollo
        self.merma = merma
        self.prendas = []

    def agregar_prenda(self, prenda):
        if not isinstance(prenda, Prenda):
            raise TypeError("Solo se pueden agregar objetos de tipo Prenda.")
        self.prendas.append(prenda)

    def calcular(self):
        if not self.prendas:
            raise ValueError("No hay prendas en la cotización.")

        resultados = []
        costo_total = 0
        venta_total = 0

        for p in self.prendas:
            try:
                area = p.area_total()
                metros_estimados = area * (1 + self.merma) / (self.ancho_rollo * self.largo_rollo)

                # Si se definieron metros comprados, se usa ese valor
                metros = self.metros_comprados if self.metros_comprados is not None else metros_estimados

                costo_dtf = metros * self.costo_metro
                costo_prendas = p.cantidad * p.costo_prenda
                costo = costo_prendas + costo_dtf
                venta = p.cantidad * p.precio_venta
                ganancia = venta - costo

                resultados.append({
                    "nombre": p.nombre,
                    "tipo": p.tipo,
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
            except Exception as e:
                resultados.append({
                    "nombre": p.nombre,
                    "error": f"Error al calcular: {str(e)}"
                })

        ganancia_total = venta_total - costo_total
        return resultados, costo_total, venta_total, ganancia_total
