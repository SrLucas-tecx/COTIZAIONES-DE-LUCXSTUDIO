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
        self.costo_rollo = ttk.Entry(frame_config); self._add_field(frame_config, "Costo por rollo", self.costo_rollo, 1)
        self.ancho_rollo = ttk.Entry(frame_config); self._add_field(frame_config, "Ancho rollo (cm)", self.ancho_rollo, 2)
        self.largo_rollo = ttk.Entry(frame_config); self._add_field(frame_config, "Largo rollo (cm)", self.largo_rollo, 3)
        self.merma = ttk.Entry(frame_config); self._add_field(frame_config, "Merma (%)", self.merma, 4)

        # Entradas de prenda
        frame_inputs = ttk.LabelFrame(root, text="Datos de prenda")
        frame_inputs.pack(fill="x", padx=10, pady=5)

        self.nombre = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Nombre", self.nombre, 0)
        self.cantidad = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Cantidad", self.cantidad, 1)
        self.costo = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Costo prenda", self.costo, 2)
        self.precio = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Precio venta", self.precio, 3)
        self.ancho = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Estampado ancho", self.ancho, 4)
        self.alto = ttk.Entry(frame_inputs); self._add_field(frame_inputs, "Estampado alto", self.alto, 5)

        ttk.Button(frame_inputs, text="Agregar", command=self.agregar).grid(row=6, column=0, columnspan=2, pady=5)

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("Nombre","Cantidad","Costo","Precio","Ancho","Alto"), show="headings")
        for c in ("Nombre","Cantidad","Costo","Precio","Ancho","Alto"):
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
                [(float(self.ancho.get()), float(self.alto.get()))]
            )
            self.tabla.insert("", "end", values=(p.nombre, p.cantidad, p.costo_prenda, p.precio_venta, self.ancho.get(), self.alto.get()))
        except ValueError:
            messagebox.showerror("Error", "Verifica los datos ingresados.")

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
            cotizacion = Cotizacion(
                costo_metro=float(self.costo_metro.get()),
                costo_rollo=float(self.costo_rollo.get() or 0),
                ancho_rollo=float(self.ancho_rollo.get() or 58),
                largo_rollo=float(self.largo_rollo.get() or 100),
                merma=float(self.merma.get() or 0) / 100
            )

            for item in self.tabla.get_children():
                nombre, cantidad, costo, precio, ancho, alto = self.tabla.item(item, "values")
                p = Prenda(nombre, int(cantidad), float(costo), float(precio), [(float(ancho), float(alto))])
                cotizacion.agregar_prenda(p)

            resultados, costo_total, venta_total, ganancia = cotizacion.calcular()
            texto = f"Costo total: {dinero(costo_total)}\nVenta total: {dinero(venta_total)}\nGanancia: {dinero(ganancia)}"
            messagebox.showinfo("Resultado", texto)

        except ValueError:
            messagebox.showerror("Error", "Verifica que los campos de configuración tengan números válidos.")
