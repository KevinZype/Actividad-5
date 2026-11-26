# Ejercicio 2 - Hotel
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime

# Colores
COLOR_FONDO = "#fafafa"
COLOR_PANEL = "#eeeeee"
COLOR_TEXTO = "#2b2b2b"
COLOR_SUAVE = "#9a9a9a"
COLOR_LINEA = "#bdbdbd"
COLOR_OCUPADA = "#b23b3b"
FUENTE = ("Segoe UI", 10)
FUENTE_TITULO = ("Segoe UI", 11, "bold")
FUENTE_SECCION = ("Segoe UI", 9)

# Programa del ejercicio
class Habitacion:
    def __init__(self, numero, precio):
        self.numero = numero
        self.precio = precio
        self.disponible = True
        self.fecha_ingreso = None
        self.nombre = None
        self.apellidos = None
        self.documento = None

    def ocupar(self, fecha_ingreso, nombre, apellidos, documento):
        self.disponible = False
        self.fecha_ingreso = fecha_ingreso
        self.nombre = nombre
        self.apellidos = apellidos
        self.documento = documento

    def liberar(self):
        self.disponible = True
        self.fecha_ingreso = None
        self.nombre = None
        self.apellidos = None
        self.documento = None


def campo_subrayado(padre, ancho=18):
    marco = tk.Frame(padre, bg=COLOR_FONDO)
    entrada = tk.Entry(marco, relief="flat", bg=COLOR_FONDO, fg=COLOR_TEXTO,
                        insertbackground=COLOR_TEXTO, font=FUENTE, width=ancho,
                        highlightthickness=0, bd=0)
    entrada.pack(fill="x", ipady=2)
    tk.Frame(marco, bg=COLOR_LINEA, height=1).pack(fill="x")
    return marco, entrada


# Botones planos hechos con Label, para que se vean iguales en Windows y Mac
# (tk.Button se dibuja con el estilo nativo de cada sistema y no respeta los colores)
def boton_plano(padre, texto, comando, ancho=None):
    boton = tk.Label(padre, text=texto, font=FUENTE, bg=COLOR_PANEL, fg=COLOR_TEXTO,
                      padx=16, pady=6, cursor="hand2")
    if ancho:
        boton.config(width=ancho, anchor="center")
    boton.habilitado = True

    def al_entrar(_e):
        if boton.habilitado:
            boton.config(bg=COLOR_LINEA)

    def al_salir(_e):
        if boton.habilitado:
            boton.config(bg=COLOR_PANEL)

    def al_clic(_e):
        if boton.habilitado:
            comando()

    boton.bind("<Enter>", al_entrar)
    boton.bind("<Leave>", al_salir)
    boton.bind("<Button-1>", al_clic)
    return boton


def fijar_habilitado(boton, habilitado):
    boton.habilitado = habilitado
    if habilitado:
        boton.config(bg=COLOR_PANEL, fg=COLOR_TEXTO, cursor="hand2")
    else:
        boton.config(bg=COLOR_FONDO, fg=COLOR_LINEA, cursor="arrow")


def fila_menu(padre, texto, comando):
    fila = tk.Label(padre, text=texto, font=FUENTE, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                     anchor="w", padx=18, pady=11, cursor="hand2")
    fila.pack(fill="x")
    tk.Frame(padre, bg=COLOR_LINEA, height=1).pack(fill="x")

    fila.bind("<Enter>", lambda _e: fila.config(bg=COLOR_PANEL))
    fila.bind("<Leave>", lambda _e: fila.config(bg=COLOR_FONDO))
    fila.bind("<Button-1>", lambda _e: comando())
    return fila


class HotelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel")
        self.root.configure(bg=COLOR_FONDO)
        self.root.geometry("300x180")
        self.root.resizable(False, False)

        estilo = ttk.Style()
        estilo.theme_use("clam")

        self.habitaciones = []
        for numero in range(1, 11):
            precio = 120000 if numero <= 5 else 160000
            self.habitaciones.append(Habitacion(numero, precio))

        # Menú con las opciones visibles directamente en la ventana
        tk.Label(root, text="MENÚ", font=FUENTE_SECCION, bg=COLOR_FONDO,
                  fg=COLOR_SUAVE).pack(anchor="w", padx=18, pady=(18, 6))

        fila_menu(root, "Consultar habitaciones", self.ventana_consultar)
        fila_menu(root, "Salida de huéspedes", self.iniciar_salida)

    def ventana_consultar(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Habitaciones")
        ventana.configure(bg=COLOR_FONDO)

        marco_grilla = tk.Frame(ventana, bg=COLOR_FONDO, padx=20, pady=20)
        marco_grilla.pack()

        for indice, habitacion in enumerate(self.habitaciones):
            fila = indice // 5
            columna = indice % 5
            marco_celda = tk.Frame(marco_grilla, bg=COLOR_FONDO)
            marco_celda.grid(row=fila, column=columna, padx=14, pady=10)
            tk.Label(marco_celda, text=f"Habitación {habitacion.numero}", bg=COLOR_FONDO,
                      fg=COLOR_TEXTO, font=FUENTE_TITULO).pack()
            estado = "Disponible" if habitacion.disponible else "No disponible"
            color_estado = COLOR_TEXTO if habitacion.disponible else COLOR_OCUPADA
            tk.Label(marco_celda, text=estado, bg=COLOR_FONDO, fg=color_estado,
                      font=FUENTE).pack()

        marco_reserva = tk.Frame(ventana, bg=COLOR_FONDO, pady=15)
        marco_reserva.pack()
        tk.Label(marco_reserva, text="Habitación a reservar:", bg=COLOR_FONDO,
                  fg=COLOR_TEXTO, font=FUENTE).pack(side="left", padx=(0, 8))
        spin_habitacion = tk.Spinbox(marco_reserva, from_=1, to=10, width=4, font=FUENTE,
                                      relief="flat", justify="center", bg=COLOR_FONDO,
                                      fg=COLOR_TEXTO, insertbackground=COLOR_TEXTO,
                                      buttonbackground=COLOR_PANEL, highlightthickness=0)
        spin_habitacion.pack(side="left", padx=(0, 8))

        def aceptar():
            numero = int(spin_habitacion.get())
            habitacion = self.habitaciones[numero - 1]
            if not habitacion.disponible:
                messagebox.showerror("Hotel", f"La habitación {numero} ya está ocupada")
                return
            ventana.destroy()
            self.ventana_ingreso(habitacion)

        boton_plano(marco_reserva, "Aceptar", aceptar).pack(side="left")

    def ventana_ingreso(self, habitacion):
        ventana = tk.Toplevel(self.root)
        ventana.title("Ingreso")
        ventana.configure(bg=COLOR_FONDO)

        contenedor = tk.Frame(ventana, bg=COLOR_FONDO, padx=22, pady=18)
        contenedor.pack()

        tk.Label(contenedor, text=f"Habitación: {habitacion.numero}", bg=COLOR_FONDO,
                  fg=COLOR_TEXTO, font=FUENTE_TITULO).grid(row=0, column=0, columnspan=2,
                                                            sticky="w", pady=(0, 10))

        tk.Label(contenedor, text="Fecha (aaaa-mm-dd):", bg=COLOR_FONDO, fg=COLOR_TEXTO,
                  font=FUENTE).grid(row=1, column=0, sticky="w", pady=6)
        marco_fecha, entry_fecha = campo_subrayado(contenedor)
        marco_fecha.grid(row=1, column=1, padx=(12, 0), pady=6)

        tk.Label(contenedor, text="Huésped", bg=COLOR_FONDO, fg=COLOR_TEXTO,
                  font=FUENTE_TITULO).grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 4))

        tk.Label(contenedor, text="Nombre:", bg=COLOR_FONDO, fg=COLOR_TEXTO,
                  font=FUENTE).grid(row=3, column=0, sticky="w", pady=6)
        marco_nombre, entry_nombre = campo_subrayado(contenedor)
        marco_nombre.grid(row=3, column=1, padx=(12, 0), pady=6)

        tk.Label(contenedor, text="Apellidos:", bg=COLOR_FONDO, fg=COLOR_TEXTO,
                  font=FUENTE).grid(row=4, column=0, sticky="w", pady=6)
        marco_apellidos, entry_apellidos = campo_subrayado(contenedor)
        marco_apellidos.grid(row=4, column=1, padx=(12, 0), pady=6)

        tk.Label(contenedor, text="Doc. Identidad:", bg=COLOR_FONDO, fg=COLOR_TEXTO,
                  font=FUENTE).grid(row=5, column=0, sticky="w", pady=6)
        marco_doc, entry_doc = campo_subrayado(contenedor)
        marco_doc.grid(row=5, column=1, padx=(12, 0), pady=6)

        def aceptar():
            texto_fecha = entry_fecha.get().strip()
            nombre = entry_nombre.get().strip()
            apellidos = entry_apellidos.get().strip()
            documento = entry_doc.get().strip()

            if not texto_fecha or not nombre or not apellidos or not documento:
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            try:
                fecha = datetime.strptime(texto_fecha, "%Y-%m-%d").date()
            except ValueError:
                messagebox.showerror("Error", "La fecha debe tener el formato aaaa-mm-dd")
                return

            habitacion.ocupar(fecha, nombre, apellidos, documento)
            ventana.destroy()
            messagebox.showinfo("Mensaje", "El huésped ha sido registrado")

        def cancelar():
            ventana.destroy()

        marco_botones = tk.Frame(contenedor, bg=COLOR_FONDO)
        marco_botones.grid(row=6, column=0, columnspan=2, pady=(16, 0))
        boton_plano(marco_botones, "Aceptar", aceptar).pack(side="left", padx=6)
        boton_plano(marco_botones, "Cancelar", cancelar).pack(side="left", padx=6)

    def iniciar_salida(self):
        texto = simpledialog.askstring("Salida de huéspedes", "Ingrese número de habitación",
                                        parent=self.root)
        if texto is None:
            return
        texto = texto.strip()
        if not texto.isdigit() or not (1 <= int(texto) <= 10):
            messagebox.showerror("Error", "Número de habitación inválido")
            return

        habitacion = self.habitaciones[int(texto) - 1]
        if habitacion.disponible:
            messagebox.showerror("Error", f"La habitación {habitacion.numero} no está ocupada")
            return

        self.ventana_salida(habitacion)

    def ventana_salida(self, habitacion):
        ventana = tk.Toplevel(self.root)
        ventana.title("Salida huésped")
        ventana.configure(bg=COLOR_FONDO)

        contenedor = tk.Frame(ventana, bg=COLOR_FONDO, padx=22, pady=18)
        contenedor.pack()

        tk.Label(contenedor, text=f"Habitación: {habitacion.numero}", bg=COLOR_FONDO,
                  fg=COLOR_TEXTO, font=FUENTE_TITULO).pack(anchor="w", pady=(0, 4))
        texto_ingreso = habitacion.fecha_ingreso.strftime("%Y/%m/%d")
        tk.Label(contenedor, text=f"Fecha de ingreso: {texto_ingreso}", bg=COLOR_FONDO,
                  fg=COLOR_TEXTO, font=FUENTE).pack(anchor="w", pady=(0, 12))

        tk.Label(contenedor, text="Fecha de salida (aaaa-mm-dd):", bg=COLOR_FONDO,
                  fg=COLOR_TEXTO, font=FUENTE).pack(anchor="w")
        marco_fecha, entry_fecha = campo_subrayado(contenedor)
        marco_fecha.pack(pady=(0, 12))

        boton_plano(contenedor, "Calcular", lambda: calcular()).pack(pady=(0, 12))

        etiqueta_dias = tk.Label(contenedor, text="Cantidad de días:", bg=COLOR_FONDO,
                                  fg=COLOR_TEXTO, font=FUENTE_TITULO)
        etiqueta_dias.pack(anchor="w")
        etiqueta_total = tk.Label(contenedor, text="Total: $", bg=COLOR_FONDO,
                                   fg=COLOR_TEXTO, font=FUENTE_TITULO)
        etiqueta_total.pack(anchor="w", pady=(0, 12))

        boton_registrar = boton_plano(contenedor, "Registrar Salida", lambda: registrar_salida())
        boton_registrar.pack()
        fijar_habilitado(boton_registrar, False)

        datos_calculo = {}

        def calcular():
            texto_salida = entry_fecha.get().strip()
            try:
                fecha_salida = datetime.strptime(texto_salida, "%Y-%m-%d").date()
            except ValueError:
                messagebox.showerror("Error", "La fecha debe tener el formato aaaa-mm-dd")
                return
            if fecha_salida <= habitacion.fecha_ingreso:
                messagebox.showerror("Error", "La fecha de salida debe ser mayor a la de ingreso")
                return

            dias = (fecha_salida - habitacion.fecha_ingreso).days
            total = dias * habitacion.precio
            etiqueta_dias.config(text=f"Cantidad de días: {dias}")
            etiqueta_total.config(text=f"Total: ${total}")
            datos_calculo["dias"] = dias
            datos_calculo["total"] = total
            fijar_habilitado(boton_registrar, True)

        def registrar_salida():
            habitacion.liberar()
            ventana.destroy()
            messagebox.showinfo("Mensaje", "La salida ha sido registrada")


if __name__ == "__main__":
    raiz = tk.Tk()
    app = HotelApp(raiz)
    raiz.mainloop()