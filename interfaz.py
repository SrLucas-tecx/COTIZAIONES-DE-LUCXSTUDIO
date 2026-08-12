import tkinter as tk
from tkinter import ttk, messagebox
from Cotizador import Prenda, Cotizacion

def dinero(x):
    return f"${x:,.2f} MXN"

class CotizadorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cotizador de Ropa + DTF")

        # Configuración DTF
        frame_config = ttk.LabelFrame(root, text="Configuración DTF")
        frame_config.pack(fill="x", padx=10, pady=5)

        self.costo_metro = ttk.Entry(frame_config); self._add_field(frame_config, "Costo metro DTF", self.costo_metro, 0)
        self.metros_comprados = ttk.Entry(frame_config); self._add_field(frame_config, "Metros comprados (opcional)", self.metros_comprados, 1)
        self.ancho_rollo = ttk.Entry(frame_config); self._add_field(frame_config, "Ancho rollo (cm)", self.ancho_rollo, 2)
        self.largo_rollo = ttk.Entry(frame_config); self._add_field(frame_config, "Largo rollo (cm)", self.largo_rollo, 3)
        self.merma = ttk.Entry(frame_config); self._add_field(frame_config, "Merma (%) opcional", self.merma, 4)

        # Entradas de prenda
        frame_inputs = ttk.LabelFrame(root, text="Datos de prenda")
        frame_inputs.pack(fill="x", padx=10, pady=5)

        self.nombre = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Nombre", self.nombre, 0)
        self.cantidad = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Cantidad", self.cantidad, 1)
        self.costo = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Costo prenda", self.costo, 2)
        self.precio = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Precio venta", self.precio, 3)
        self.ancho = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Estampado ancho", self.ancho, 4)
        self.alto = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Estampado alto", self.alto, 5)

        # Tipo de ítem
        ttk.Label(frame_inputs, text="Tipo de ítem").grid(row=6, column=0, sticky="w")
        self.tipo = ttk.Combobox(frame_inputs, values=["estampado", "sticker"])
        self.tipo.current(0)
        self.tipo.grid(row=6, column=1, padx=5, pady=2)

        # Talla
        ttk.Label(frame_inputs, text="Talla").grid(row=7, column=0, sticky="w")
        self.talla = ttk.Combobox(frame_inputs, values=["XS", "S", "M", "L", "XL"])
        self.talla.current(2)  # por defecto "M"
        self.talla.grid(row=7, column=1, padx=5, pady=2)

        ttk.Button(frame_inputs, text="Agregar", command=self.agregar).grid(row=8, column=0, columnspan=2, pady=5)

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("Nombre","Tipo","Talla","Cantidad","Costo","Precio","Ancho","Alto"), show="headings")
        for c in ("Nombre","Tipo","Talla","Cantidad","Costo","Precio","Ancho","Alto"):
            self.tabla.heading(c, text=c)
        self.tabla.pack(fill="both", expand=True, padx=10, pady=5)

        # Botones de acción
        ttk.Button(root, text="Calcular", command=self.calcular).pack(pady=5)
        ttk.Button(root, text="Eliminar", command=self.eliminar).pack(pady=5)

    def _add_field(self, frame, label, entry, row):
        ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w")
        entry.grid(row=row, column=1, padx=5, pady=2)

    def agregar(self):
        try:
            p = Prenda(
                self.nombre.get(),
                int(self.cantidad.get()),
                float(self.costo.get()),
                float(self.precio.get()),
                [(float(self.ancho.get()), float(self.alto.get()))],
                tipo=self.tipo.get()
            )
            self.tabla.insert("", "end", values=(p.nombre, p.tipo, self.talla.get(), p.cantidad, p.costo_prenda, p.precio_venta, self.ancho.get(), self.alto.get()))
        except ValueError as e:
            messagebox.showerror("Error", f"Datos inválidos: {e}")

    def eliminar(self):
        sel = self.tabla.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecciona una prenda para eliminar.")
            return
        for item in sel:
            self.tabla.delete(item)
        messagebox.showinfo("Eliminado", "Prenda(s) eliminada(s) correctamente.")

    def calcular(self):
        try:
            costo_metro = float(self.costo_metro.get())
            metros_comprados = float(self.metros_comprados.get()) if self.metros_comprados.get() else None
            ancho_rollo = float(self.ancho_rollo.get() or 58)
            largo_rollo = float(self.largo_rollo.get() or 100)
            merma = float(self.merma.get() or 0) / 100

            cotizacion = Cotizacion(
                costo_metro=costo_metro,
                metros_comprados=metros_comprados,
                ancho_rollo=ancho_rollo,
                largo_rollo=largo_rollo,
                merma=merma
            )

            for item in self.tabla.get_children():
                nombre, tipo, talla, cantidad, costo, precio, ancho, alto = self.tabla.item(item, "values")
                p = Prenda(nombre, int(cantidad), float(costo), float(precio), [(float(ancho), float(alto))], tipo=tipo)
                cotizacion.agregar_prenda(p)

            resultados, costo_total, venta_total, ganancia = cotizacion.calcular()
            texto = f"Costo total: {dinero(costo_total)}\nVenta total: {dinero(venta_total)}\nGanancia: {dinero(ganancia)}"
            messagebox.showinfo("Resultado", texto)

        except ValueError as e:
            messagebox.showerror("Error", f"Configuración inválida: {e}")
