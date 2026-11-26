# Ejercicio 1 - Nómina
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os

# Colores
COLOR_FONDO = "#fafafa"
COLOR_PANEL = "#eeeeee"
COLOR_TEXTO = "#2b2b2b"
COLOR_SUAVE = "#9a9a9a"
COLOR_LINEA = "#bdbdbd"
FUENTE = ("Segoe UI", 10)
FUENTE_TITULO = ("Segoe UI", 11, "bold")
FUENTE_SECCION = ("Segoe UI", 9)

# Programa del ejercicio
class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario_dia,
                 dias_trabajados, otros_ingresos, pagos_salud, aporte_pensiones):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def sueldo_mensual(self):
        return (self.dias_trabajados * self.salario_dia) + self.otros_ingresos \
            - self.pagos_salud - self.aporte_pensiones


def campo_subrayado(padre, ancho=20):
    marco = tk.Frame(padre, bg=COLOR_FONDO)
    entrada = tk.Entry(marco, relief="flat", bg=COLOR_FONDO, fg=COLOR_TEXTO,
                        insertbackground=COLOR_TEXTO, font=FUENTE, width=ancho,
                        highlightthickness=0, bd=0)
    entrada.pack(fill="x", ipady=2)
    tk.Frame(marco, bg=COLOR_LINEA, height=1).pack(fill="x")
    return marco, entrada


def leer_numero(texto):
    return float(texto.strip().replace(",", "."))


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


def fila_menu(padre, texto, comando):
    fila = tk.Label(padre, text=texto, font=FUENTE, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                     anchor="w", padx=18, pady=11, cursor="hand2")
    fila.pack(fill="x")
    tk.Frame(padre, bg=COLOR_LINEA, height=1).pack(fill="x")

    fila.bind("<Enter>", lambda _e: fila.config(bg=COLOR_PANEL))
    fila.bind("<Leave>", lambda _e: fila.config(bg=COLOR_FONDO))
    fila.bind("<Button-1>", lambda _e: comando())
    return fila


class NominaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Nómina")
        self.root.configure(bg=COLOR_FONDO)
        self.root.geometry("300x230")
        self.root.resizable(False, False)

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TCombobox", fieldbackground=COLOR_FONDO,
                          background=COLOR_FONDO, foreground=COLOR_TEXTO)
        estilo.configure("Treeview", background="white", fieldbackground="white",
                          foreground=COLOR_TEXTO, rowheight=24, font=FUENTE)
        estilo.configure("Treeview.Heading", background=COLOR_PANEL,
                          foreground=COLOR_TEXTO, font=FUENTE_TITULO)

        self.empleados = []

        # Menú con las opciones visibles directamente en la ventana
        tk.Label(root, text="MENÚ", font=FUENTE_SECCION, bg=COLOR_FONDO,
                  fg=COLOR_SUAVE).pack(anchor="w", padx=18, pady=(18, 6))

        fila_menu(root, "Agregar empleado", self.ventana_agregar)
        fila_menu(root, "Calcular nómina", self.ventana_calcular)
        fila_menu(root, "Guardar archivo", self.guardar_archivo)

    def ventana_agregar(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Agregar Empleado")
        ventana.configure(bg=COLOR_FONDO)
        ventana.resizable(False, False)

        contenedor = tk.Frame(ventana, bg=COLOR_FONDO, padx=25, pady=20)
        contenedor.pack()

        def etiqueta(texto, fila):
            tk.Label(contenedor, text=texto, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                      font=FUENTE).grid(row=fila, column=0, sticky="w", pady=7)

        etiqueta("Nombre:", 0)
        marco_nombre, entry_nombre = campo_subrayado(contenedor)
        marco_nombre.grid(row=0, column=1, padx=(12, 0), pady=7)

        etiqueta("Apellidos:", 1)
        marco_apellidos, entry_apellidos = campo_subrayado(contenedor)
        marco_apellidos.grid(row=1, column=1, padx=(12, 0), pady=7)

        etiqueta("Cargo:", 2)
        combo_cargo = ttk.Combobox(contenedor, values=["Directivo", "Estratégico", "Operativo"],
                                     state="readonly", font=FUENTE, width=16)
        combo_cargo.current(0)
        combo_cargo.grid(row=2, column=1, padx=(12, 0), pady=7, sticky="w")

        etiqueta("Género:", 3)
        genero_var = tk.StringVar(value="Masculino")
        marco_genero = tk.Frame(contenedor, bg=COLOR_FONDO)
        marco_genero.grid(row=3, column=1, padx=(12, 0), pady=7, sticky="w")
        tk.Radiobutton(marco_genero, text="Masculino", variable=genero_var, value="Masculino",
                        bg=COLOR_FONDO, fg=COLOR_TEXTO, font=FUENTE, selectcolor=COLOR_FONDO,
                        activebackground=COLOR_FONDO).pack(anchor="w")
        tk.Radiobutton(marco_genero, text="Femenino", variable=genero_var, value="Femenino",
                        bg=COLOR_FONDO, fg=COLOR_TEXTO, font=FUENTE, selectcolor=COLOR_FONDO,
                        activebackground=COLOR_FONDO).pack(anchor="w")

        etiqueta("Salario por día:", 4)
        marco_salario, entry_salario = campo_subrayado(contenedor)
        marco_salario.grid(row=4, column=1, padx=(12, 0), pady=7)

        etiqueta("Días trabajados al mes:", 5)
        spin_dias = tk.Spinbox(contenedor, from_=1, to=31, width=6, font=FUENTE,
                                relief="flat", justify="center", bg=COLOR_FONDO,
                                fg=COLOR_TEXTO, insertbackground=COLOR_TEXTO,
                                buttonbackground=COLOR_PANEL, highlightthickness=0)
        spin_dias.grid(row=5, column=1, padx=(12, 0), pady=7, sticky="w")

        etiqueta("Otros ingresos:", 6)
        marco_otros, entry_otros = campo_subrayado(contenedor)
        marco_otros.grid(row=6, column=1, padx=(12, 0), pady=7)

        etiqueta("Pagos por salud:", 7)
        marco_salud, entry_salud = campo_subrayado(contenedor)
        marco_salud.grid(row=7, column=1, padx=(12, 0), pady=7)

        etiqueta("Aportes pensiones:", 8)
        marco_pensiones, entry_pensiones = campo_subrayado(contenedor)
        marco_pensiones.grid(row=8, column=1, padx=(12, 0), pady=7)

        def borrar():
            entry_nombre.delete(0, tk.END)
            entry_apellidos.delete(0, tk.END)
            combo_cargo.current(0)
            genero_var.set("Masculino")
            entry_salario.delete(0, tk.END)
            spin_dias.delete(0, "end")
            spin_dias.insert(0, "1")
            entry_otros.delete(0, tk.END)
            entry_salud.delete(0, tk.END)
            entry_pensiones.delete(0, tk.END)

        def agregar():
            nombre = entry_nombre.get().strip()
            apellidos = entry_apellidos.get().strip()
            if not nombre or not apellidos:
                messagebox.showerror("Error", "Nombre y apellidos son obligatorios")
                return
            try:
                salario = leer_numero(entry_salario.get())
                dias = int(spin_dias.get())
                otros = leer_numero(entry_otros.get())
                salud = leer_numero(entry_salud.get())
                pensiones = leer_numero(entry_pensiones.get())
            except ValueError:
                messagebox.showerror("Error", "Verifica que los valores numéricos sean correctos")
                return

            empleado = Empleado(nombre, apellidos, combo_cargo.get(), genero_var.get(),
                                 salario, dias, otros, salud, pensiones)
            self.empleados.append(empleado)
            messagebox.showinfo("Nómina", "Empleado agregado")
            borrar()

        marco_botones = tk.Frame(contenedor, bg=COLOR_FONDO)
        marco_botones.grid(row=9, column=0, columnspan=2, pady=(18, 0))
        boton_plano(marco_botones, "Agregar", agregar).pack(side="left", padx=6)
        boton_plano(marco_botones, "Borrar", borrar).pack(side="left", padx=6)

    def ventana_calcular(self):
        if not self.empleados:
            messagebox.showinfo("Nómina", "No hay empleados registrados")
            return

        ventana = tk.Toplevel(self.root)
        ventana.title("Calcular nómina")
        ventana.configure(bg=COLOR_FONDO)

        tabla = ttk.Treeview(ventana, columns=("nombre", "apellidos", "sueldo"),
                              show="headings", height=8)
        tabla.heading("nombre", text="Nombre")
        tabla.heading("apellidos", text="Apellidos")
        tabla.heading("sueldo", text="Sueldo mensual")
        tabla.column("nombre", width=110)
        tabla.column("apellidos", width=110)
        tabla.column("sueldo", width=130, anchor="e")
        tabla.pack(padx=18, pady=18)

        total = 0
        for empleado in self.empleados:
            sueldo = empleado.sueldo_mensual()
            total += sueldo
            tabla.insert("", "end", values=(empleado.nombre, empleado.apellidos,
                                             f"$ {sueldo:,.0f}"))

        marco_total = tk.Frame(ventana, bg=COLOR_PANEL)
        marco_total.pack(fill="x", padx=18, pady=(0, 18))
        tk.Label(marco_total, text=f"Total nómina: $ {total:,.0f}", bg=COLOR_PANEL,
                  fg=COLOR_TEXTO, font=FUENTE_TITULO).pack(pady=10)

    def guardar_archivo(self):
        if not self.empleados:
            messagebox.showinfo("Nómina", "No hay empleados registrados")
            return

        carpeta = filedialog.askdirectory(title="Selecciona la carpeta destino")
        if not carpeta:
            return

        ruta = os.path.join(carpeta, "Nomina.txt")
        total = 0
        with open(ruta, "w", encoding="utf-8") as archivo:
            for empleado in self.empleados:
                sueldo = empleado.sueldo_mensual()
                total += sueldo
                archivo.write(f"Nombre = {empleado.nombre}\n")
                archivo.write(f"Apellidos = {empleado.apellidos}\n")
                archivo.write(f"Cargo = {empleado.cargo.upper()}\n")
                archivo.write(f"Género = {empleado.genero.upper()}\n")
                archivo.write(f"Salario = ${empleado.salario_dia}\n")
                archivo.write(f"Días trabajados = {empleado.dias_trabajados}\n")
                archivo.write(f"Otros ingresos = ${empleado.otros_ingresos}\n")
                archivo.write(f"Pagos salud = ${empleado.pagos_salud}\n")
                archivo.write(f"Aportes pensiones = ${empleado.aporte_pensiones}\n")
                archivo.write(f"Sueldo mensual = ${sueldo}\n")
                archivo.write("---------\n")
            archivo.write(f"Total nómina = ${total}\n")

        messagebox.showinfo("Nómina", f"Archivo guardado en:\n{ruta}")


if __name__ == "__main__":
    raiz = tk.Tk()
    app = NominaApp(raiz)
    raiz.mainloop()