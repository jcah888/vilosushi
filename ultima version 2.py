import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import csv
import os

# Menú completo por categorías
menu_categorias = {
    "Combos": {
        "Combo 1 - 50 variadas + 6 hots": 29000,
        "Combo 2 - 30 salmón + 4 hots": 33000,
        "Combo 3 - 50 variadas + 4 spring rolls": 29000,
        "Combo 4 - 30 salmón + 2 spring rolls": 33000,
        "Combo 5 - 30 variadas + 2 spring rolls": 22500,
        "Combo 6 - 12 salmón + 12 variadas + 2 arrolladitos": 21000,
        "Combo 7 - 100 variadas + 10 hots": 51000
    },
    "Variados": {
        "Tabla 15 piezas variadas": 12000,
        "Tabla 20 piezas variadas": 15500,
        "Tabla 30 piezas variadas": 20000,
        "Tabla 40 piezas variadas": 23500,
        "Tabla 50 piezas variadas": 26000
    },
    "Salmón": {
        "Tabla 15 piezas salmón": 18000,
        "Tabla 20 piezas salmón": 23000,
        "Tabla 30 piezas salmón": 31000,
        "Tabla 40 piezas salmón": 38500,
        "Tabla 50 piezas salmón": 46000
    },
    "Premium": {
        "Tabla 15 piezas premium": 16000,
        "Tabla 20 piezas premium": 20000,
        "Tabla 30 piezas premium": 28000,
        "Tabla 40 piezas premium": 35000,
        "Tabla 50 piezas premium": 41000
    },
    "Salads": {
        "Sushi Salad Salmón": 15500,
        "Sushi Salad Langostinos": 12500,
        "Sushi Salad Kanikama": 11500,
        "Sushi Salad Atún": 11500,
        "Sushi Salad Veggie": 11500
    },
    "Temakis": {
        "Temaki Salmón Fresco x2": 15500,
        "Temaki Salmón Ahumado x2": 17000,
        "Temaki Langostinos x2": 12500,
        "Temaki Kanikama x2": 11500,
        "Temaki Atún x2": 11500,
        "Temaki Veggie x2": 11500
    },
    "Calientes": {
        "Hot Rolls x10": 15000,
        "Spring Rolls": 8000,
        "Sake Panko x5": 10000,
        "Hot Langos x8": 13000,
        "Langos Crocantes": 7000
    }
}

class SushiApp:
    def __init__(self, root):
        self.root = root
        self.pedido_actual = []
        self.pedidos_en_curso = []
        
        self.setup_ui()
    
    def setup_ui(self):
        self.root.title("Gestión de Pedidos - Vilo Sushi")
        self.root.geometry("900x800")
        
        # Frame cliente
        frame_cliente = tk.Frame(self.root)
        frame_cliente.pack(pady=10, padx=20, fill="x")
        
        # Fila 1
        tk.Label(frame_cliente, text="Teléfono:", font=("Arial", 10)).grid(row=0, column=0, padx=5, pady=2, sticky="w")
        self.entrada_telefono = tk.Entry(frame_cliente, width=25, font=("Arial", 10))
        self.entrada_telefono.grid(row=0, column=1, padx=5, pady=2)
        
        tk.Label(frame_cliente, text="Retira:", font=("Arial", 10)).grid(row=0, column=2, padx=5, pady=2, sticky="w")
        self.var_retira = tk.StringVar(value="Sí")
        tk.OptionMenu(frame_cliente, self.var_retira, "Sí", "No").grid(row=0, column=3, padx=5, pady=2)
        
        # Fila 2
        tk.Label(frame_cliente, text="Dirección:", font=("Arial", 10)).grid(row=1, column=0, padx=5, pady=2, sticky="w")
        self.entrada_direccion = tk.Entry(frame_cliente, width=25, font=("Arial", 10))
        self.entrada_direccion.grid(row=1, column=1, padx=5, pady=2)
        
        tk.Label(frame_cliente, text="Envío (número):", font=("Arial", 10)).grid(row=1, column=2, padx=5, pady=2, sticky="w")
        self.entrada_envio = tk.Entry(frame_cliente, width=10, font=("Arial", 10))
        self.entrada_envio.grid(row=1, column=3, padx=5, pady=2)
        
        # Fila 3
        tk.Label(frame_cliente, text="Forma de pago:", font=("Arial", 10)).grid(row=2, column=0, padx=5, pady=2, sticky="w")
        self.var_pago = tk.StringVar(value="Efectivo")
        tk.OptionMenu(frame_cliente, self.var_pago, "Efectivo", "Transferencia").grid(row=2, column=1, padx=5, pady=2)
        
        tk.Label(frame_cliente, text="Cambio:", font=("Arial", 10)).grid(row=2, column=2, padx=5, pady=2, sticky="w")
        self.entrada_cambio = tk.Entry(frame_cliente, width=10, font=("Arial", 10))
        self.entrada_cambio.grid(row=2, column=3, padx=5, pady=2)
        
        # Fila 4
        tk.Label(frame_cliente, text="Observaciones:", font=("Arial", 10)).grid(row=3, column=0, padx=5, pady=2, sticky="w")
        self.entrada_observaciones = tk.Entry(frame_cliente, width=50, font=("Arial", 10))
        self.entrada_observaciones.grid(row=3, column=1, columnspan=3, padx=5, pady=2, sticky="w")
        
        # Menú con scroll
        notebook = ttk.Notebook(self.root)
        notebook.pack(pady=10, padx=20, fill="both", expand=True)
        
        for categoria, productos in menu_categorias.items():
            frame = tk.Frame(notebook)
            notebook.add(frame, text=categoria)
            
            # Canvas y scrollbar para cada categoría
            canvas = tk.Canvas(frame)
            scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
            scrollable_frame = ttk.Frame(canvas)
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )
            
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            # Botones de productos
            for producto, precio in productos.items():
                btn = tk.Button(
                    scrollable_frame, 
                    text=f"{producto} - ${precio}",
                    command=lambda p=producto, pr=precio: self.agregar_producto(p, pr),
                    width=60,
                    anchor="w",
                    font=("Arial", 9)
                )
                btn.pack(pady=1, padx=5)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        
        # Pedido actual
        frame_pedido = tk.Frame(self.root)
        frame_pedido.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_pedido, text="Pedido Actual", font=("Arial", 14, "bold")).pack()
        
        # Lista con scroll
        frame_lista = tk.Frame(frame_pedido)
        frame_lista.pack(fill="x", pady=5)
        
        self.lista_pedido = tk.Listbox(frame_lista, width=80, height=6, font=("Arial", 10))
        scrollbar_lista = ttk.Scrollbar(frame_lista, orient="vertical", command=self.lista_pedido.yview)
        self.lista_pedido.configure(yscrollcommand=scrollbar_lista.set)
        
        self.lista_pedido.pack(side="left", fill="x", expand=True)
        scrollbar_lista.pack(side="right", fill="y")
        
        # Etiquetas de totales
        self.etiqueta_subtotal = tk.Label(frame_pedido, text="Subtotal: $0", font=("Arial", 11))
        self.etiqueta_subtotal.pack()
        
        self.etiqueta_envio = tk.Label(frame_pedido, text="Envío: $0", font=("Arial", 11))
        self.etiqueta_envio.pack()
        
        self.etiqueta_total = tk.Label(frame_pedido, text="TOTAL: $0", font=("Arial", 12, "bold"))
        self.etiqueta_total.pack(pady=5)
        
        # Botones de gestión
        frame_botones_gest = tk.Frame(frame_pedido)
        frame_botones_gest.pack(pady=5)
        
        tk.Button(frame_botones_gest, text="❌ Eliminar Producto", bg="orange", fg="black", font=("Arial", 10),
                 command=self.eliminar_producto).pack(side="left", padx=5)
        
        tk.Button(frame_botones_gest, text="🗑️ Limpiar Todo", bg="red", fg="white", font=("Arial", 10),
                 command=self.limpiar_todo).pack(side="left", padx=5)
        
        # Botones principales
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)
        
        tk.Button(frame_botones, text="📋 Ver Proforma", bg="purple", fg="white", font=("Arial", 11, "bold"),
                 command=self.ver_proforma, width=15).pack(side="left", padx=5)
        
        tk.Button(frame_botones, text="✅ Registrar Pedido", bg="green", fg="white", font=("Arial", 11, "bold"),
                 command=self.registrar_pedido, width=15).pack(side="left", padx=5)
        
        tk.Button(frame_botones, text="📊 Estadísticas", bg="blue", fg="white", font=("Arial", 11),
                 command=self.ver_estadisticas, width=15).pack(side="left", padx=5)
        
        tk.Button(frame_botones, text="🔍 Buscar Historial", bg="brown", fg="white", font=("Arial", 11),
                 command=self.buscar_historial, width=15).pack(side="left", padx=5)

    def calcular_envio(self):
        """CALCULO CORREGIDO: 
        - 1 → $700 (mínimo)
        - Cualquier otro número → número × 450
        - Retira → $0
        """
        try:
            if self.var_retira.get() == "Sí":
                return 0
                
            envio_texto = self.entrada_envio.get().strip()
            if not envio_texto:
                return 0
                
            envio = float(envio_texto)  # Usamos float para aceptar decimales
            if envio <= 0:
                return 0
            elif envio == 1:
                return 700  # Mínimo de envío
            else:
                return int(envio * 450)  # Cualquier otro número × 450
        except ValueError:
            return 0
    
    def actualizar_totales(self):
        """Actualiza los totales en tiempo real"""
        subtotal = sum(precio for _, precio in self.pedido_actual)
        costo_envio = self.calcular_envio()
        total_final = subtotal + costo_envio
        
        self.etiqueta_subtotal.config(text=f"Subtotal: ${subtotal}")
        self.etiqueta_envio.config(text=f"Envío: ${costo_envio}")
        self.etiqueta_total.config(text=f"TOTAL: ${total_final}")
    
    def agregar_producto(self, producto, precio):
        self.pedido_actual.append((producto, precio))
        self.actualizar_pedido()
    
    def actualizar_pedido(self):
        self.lista_pedido.delete(0, tk.END)
        
        for producto, precio in self.pedido_actual:
            self.lista_pedido.insert(tk.END, f"{producto} - ${precio}")
        
        self.actualizar_totales()
    
    def eliminar_producto(self):
        seleccion = self.lista_pedido.curselection()
        if seleccion:
            indice = seleccion[0]
            del self.pedido_actual[indice]
            self.actualizar_pedido()
    
    def limpiar_todo(self):
        self.pedido_actual.clear()
        self.actualizar_pedido()
        self.entrada_telefono.delete(0, tk.END)
        self.entrada_direccion.delete(0, tk.END)
        self.entrada_envio.delete(0, tk.END)
        self.entrada_cambio.delete(0, tk.END)
        self.entrada_observaciones.delete(0, tk.END)
        self.var_retira.set("Sí")
        self.var_pago.set("Efectivo")
    
    def ver_proforma(self):
        if not self.pedido_actual:
            messagebox.showwarning("Error", "No hay productos en el pedido")
            return
        
        if not self.entrada_telefono.get().strip():
            messagebox.showwarning("Error", "Ingrese el teléfono del cliente")
            return
        
        if self.var_retira.get() == "No" and not self.entrada_direccion.get().strip():
            messagebox.showwarning("Error", "Si no retira, ingrese la dirección")
            return
        
        total_productos = sum(precio for _, precio in self.pedido_actual)
        costo_envio = self.calcular_envio()
        total_final = total_productos + costo_envio
        
        proforma = f"""📋 PROFORMA - VILO SUSHI
══════════════════════════════════════
📅 Fecha: {datetime.now().strftime("%d/%m/%Y %H:%M")}
📞 Teléfono: {self.entrada_telefono.get()}
🚗 Retira: {self.var_retira.get()}
{f'🏠 Dirección: {self.entrada_direccion.get()}' if self.var_retira.get() == 'No' else ''}
💳 Forma de pago: {self.var_pago.get()}
{f'💰 Cambio: ${self.entrada_cambio.get()}' if self.entrada_cambio.get() else ''}

📦 PRODUCTOS:
{"".join([f'  • {producto} (${precio})\\n' for producto, precio in self.pedido_actual])}
💵 TOTALES:
  Subtotal: ${total_productos}
  Envío: ${costo_envio}
  TOTAL: ${total_final}
{f'\\n📝 OBSERVACIONES: {self.entrada_observaciones.get().upper()}' if self.entrada_observaciones.get() else ''}
══════════════════════════════════════"""
        
        # Mostrar proforma
        ventana = tk.Toplevel(self.root)
        ventana.title("Proforma - Vilo Sushi")
        ventana.geometry("550x550")
        
        texto = tk.Text(ventana, wrap=tk.WORD, font=("Courier New", 10))
        scrollbar = tk.Scrollbar(ventana, orient="vertical", command=texto.yview)
        texto.configure(yscrollcommand=scrollbar.set)
        
        texto.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")
        
        texto.insert("1.0", proforma)
        texto.config(state="disabled")
        
        frame_botones = tk.Frame(ventana)
        frame_botones.pack(pady=10)
        
        tk.Button(frame_botones, text="🖨️ Imprimir Comanda", bg="green", fg="white", font=("Arial", 11),
                 command=lambda: self.imprimir_y_guardar(ventana)).pack(side="left", padx=5)
        
        tk.Button(frame_botones, text="✏️ Seguir Editando", bg="blue", fg="white", font=("Arial", 11),
                 command=ventana.destroy).pack(side="left", padx=5)
    
    def imprimir_y_guardar(self, ventana_proforma):
        try:
            # Crear datos del pedido
            total_productos = sum(precio for _, precio in self.pedido_actual)
            costo_envio = self.calcular_envio()
            total_final = total_productos + costo_envio
            
            # Guardar en CSV
            fecha_archivo = datetime.now().strftime("%Y-%m-%d")
            nombre_archivo = f"pedidos_{fecha_archivo}.csv"
            
            archivo_existe = os.path.exists(nombre_archivo)
            
            with open(nombre_archivo, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                if not archivo_existe:
                    writer.writerow(["fecha_hora", "retira", "telefono", "direccion", 
                                   "productos", "pago", "envio", "total", "observaciones", "cambio"])
                
                productos_str = "; ".join([p for p, _ in self.pedido_actual])
                writer.writerow([
                    datetime.now().strftime("%d/%m/%Y %H:%M"),
                    self.var_retira.get(),
                    self.entrada_telefono.get(),
                    self.entrada_direccion.get(),
                    productos_str,
                    self.var_pago.get(),
                    costo_envio,
                    total_final,
                    self.entrada_observaciones.get(),
                    self.entrada_cambio.get()
                ])
            
            # Imprimir comanda
            comanda = f"""=== COMANDA VILO SUSHI ===
Fecha: {datetime.now().strftime("%d/%m/%Y %H:%M")}
Teléfono: {self.entrada_telefono.get()}
Retira: {self.var_retira.get()}
{f'Dirección: {self.entrada_direccion.get()}' if self.var_retira.get() == 'No' else ''}
Forma de pago: {self.var_pago.get()}
{f'Cambio: ${self.entrada_cambio.get()}' if self.entrada_cambio.get() else ''}

Productos:
{"".join([f'- {producto} (${precio})\\n' for producto, precio in self.pedido_actual])}
Subtotal: ${total_productos}
Envío: ${costo_envio}
TOTAL: ${total_final}
{f'\\n**OBSERVACIONES:** {self.entrada_observaciones.get().upper()}' if self.entrada_observaciones.get() else ''}
=========================="""
            
            with open("comanda.txt", "w", encoding="utf-8") as f:
                f.write(comanda)
            
            os.startfile("comanda.txt", "print")
            
            # Limpiar y cerrar
            self.limpiar_todo()
            ventana_proforma.destroy()
            messagebox.showinfo("Éxito", "¡Pedido registrado e impreso correctamente!")
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar: {e}")
    
    def registrar_pedido(self):
        self.ver_proforma()
    
    def ver_estadisticas(self):
        fecha_archivo = datetime.now().strftime("%Y-%m-%d")
        nombre_csv = f"pedidos_{fecha_archivo}.csv"
        
        if not os.path.exists(nombre_csv):
            messagebox.showinfo("Estadísticas", "No hay pedidos registrados hoy")
            return
        
        total_pedidos = 0
        total_ventas = 0
        pagos = {"Efectivo": 0, "Transferencia": 0}
        
        with open(nombre_csv, newline='', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                total_pedidos += 1
                total_ventas += float(fila["total"])
                forma_pago = fila["pago"]
                if forma_pago in pagos:
                    pagos[forma_pago] += float(fila["total"])
        
        promedio = total_ventas / total_pedidos if total_pedidos else 0
        
        resumen = f"""📊 Estadísticas del día:

Pedidos registrados: {total_pedidos}
Total vendido: ${total_ventas:.2f}
- Efectivo: ${pagos['Efectivo']:.2f}
- Transferencia: ${pagos['Transferencia']:.2f}
Promedio por pedido: ${promedio:.2f}"""
        
        messagebox.showinfo("Estadísticas", resumen)
    
    def buscar_historial(self):
        messagebox.showinfo("Búsqueda", "Función de búsqueda en desarrollo")

if __name__ == "__main__":
    root = tk.Tk()
    app = SushiApp(root)
    root.mainloop()
