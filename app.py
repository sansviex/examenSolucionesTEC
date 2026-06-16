import customtkinter as ctk
from tkinter import filedialog, messagebox
from stegano import lsb
import os
import webbrowser 
# --- Configuración de la Ventana ---
ctk.set_appearance_mode("dark")  # Modo oscuro
ctk.set_default_color_theme("blue")  # Tema de colores

class AppEsteganografia(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Herramienta de Esteganografía LSB")
        self.geometry("600x450")
        self.resizable(False, False)

        # Variables para guardar las rutas de los archivos
        self.ruta_imagen_original = None
        self.ruta_imagen_infectada = None

        # --- Crear Pestañas ---
        self.tabview = ctk.CTkTabview(self, width=550, height=400)
        self.tabview.pack(padx=20, pady=20)

        self.tab_ocultar = self.tabview.add("Inyectar Mensaje")
        self.tab_revelar = self.tabview.add("Extraer Mensaje")

        self.crear_pestaña_ocultar()
        self.crear_pestaña_revelar()

    # --- PESTAÑA 1: OCULTAR ---
    def crear_pestaña_ocultar(self):
        # Botón para buscar la imagen
        self.btn_buscar_img = ctk.CTkButton(self.tab_ocultar, text="1. Seleccionar Imagen Original (.png)", command=self.seleccionar_imagen_original)
        self.btn_buscar_img.pack(pady=10)

        self.lbl_ruta_original = ctk.CTkLabel(self.tab_ocultar, text="Ninguna imagen seleccionada", text_color="gray")
        self.lbl_ruta_original.pack(pady=5)

        # Caja de texto para el mensaje
        self.lbl_instruccion = ctk.CTkLabel(self.tab_ocultar, text="2. Escribe el mensaje secreto:")
        self.lbl_instruccion.pack(pady=5)
        
        self.txt_mensaje = ctk.CTkTextbox(self.tab_ocultar, width=400, height=100)
        self.txt_mensaje.pack(pady=5)

        # Botón para ejecutar la inyección
        self.btn_ocultar = ctk.CTkButton(self.tab_ocultar, text="3. Inyectar y Guardar", command=self.ocultar_datos, fg_color="green", hover_color="darkgreen")
        self.btn_ocultar.pack(pady=15)

    # --- PESTAÑA 2: REVELAR ---
    def crear_pestaña_revelar(self):
        # Botón para buscar la imagen alterada
        self.btn_buscar_infectada = ctk.CTkButton(self.tab_revelar, text="1. Seleccionar Imagen Alterada (.png)", command=self.seleccionar_imagen_infectada)
        self.btn_buscar_infectada.pack(pady=10)

        self.lbl_ruta_infectada = ctk.CTkLabel(self.tab_revelar, text="Ninguna imagen seleccionada", text_color="gray")
        self.lbl_ruta_infectada.pack(pady=5)

        # Botón para extraer
        self.btn_revelar = ctk.CTkButton(self.tab_revelar, text="2. Extraer Mensaje", command=self.revelar_datos, fg_color="red", hover_color="darkred")
        self.btn_revelar.pack(pady=15)

        # Caja de texto para mostrar el resultado
        self.lbl_resultado = ctk.CTkLabel(self.tab_revelar, text="Mensaje Oculto:")
        self.lbl_resultado.pack(pady=5)
        
        self.txt_resultado = ctk.CTkTextbox(self.tab_revelar, width=400, height=100, state="disabled")
        self.txt_resultado.pack(pady=5)

    # --- FUNCIONES LÓGICAS ---
    def seleccionar_imagen_original(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos PNG", "*.png")])
        if ruta:
            self.ruta_imagen_original = ruta
            self.lbl_ruta_original.configure(text=ruta.split("/")[-1]) # Muestra solo el nombre del archivo

    def seleccionar_imagen_infectada(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos PNG", "*.png")])
        if ruta:
            self.ruta_imagen_infectada = ruta
            self.lbl_ruta_infectada.configure(text=ruta.split("/")[-1])

    def ocultar_datos(self):
        mensaje = self.txt_mensaje.get("1.0", "end-1c") # Obtener el texto de la caja
        if not self.ruta_imagen_original:
            messagebox.showwarning("Error", "Primero debes seleccionar una imagen.")
            return
        if not mensaje.strip():
            messagebox.showwarning("Error", "Debes escribir un mensaje secreto.")
            return

        # Pedirle al usuario dónde guardar el archivo nuevo
        ruta_guardado = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("Archivos PNG", "*.png")], initialdir=os.getcwd()+"/imagenes_infectadas", title="Guardar imagen infectada como...")
        
        if ruta_guardado:
            try:
                imagen_secreta = lsb.hide(self.ruta_imagen_original, mensaje)
                imagen_secreta.save(ruta_guardado)
                messagebox.showinfo("Éxito", f"Mensaje ocultado correctamente en:\n{ruta_guardado}")
                self.txt_mensaje.delete("1.0", "end") # Limpiar la caja de texto
            except Exception as e:
                messagebox.showerror("Error", f"Ocurrió un problema: {e}")

    def revelar_datos(self):
        if not self.ruta_imagen_infectada:
            messagebox.showwarning("Error", "Primero debes seleccionar la imagen alterada.")
            return
        
        try:
            mensaje_extraido = lsb.reveal(self.ruta_imagen_infectada)
            
            # Habilitar la caja, insertar el texto y volver a deshabilitar (para que sea solo lectura)
            self.txt_resultado.configure(state="normal")
            self.txt_resultado.delete("1.0", "end")
            
            if mensaje_extraido:
                self.txt_resultado.insert("1.0", mensaje_extraido)
                
                # --- NUEVA LÓGICA PARA LINKS AQUÍ ---
                if mensaje_extraido.startswith("http://") or mensaje_extraido.startswith("https://") or mensaje_extraido.startswith("www."):
                    abrir = messagebox.askyesno("Enlace Detectado", "El mensaje oculto parece ser un enlace web.\n¿Deseas abrirlo en el navegador?")
                    if abrir:
                        webbrowser.open(mensaje_extraido)
                # ------------------------------------
                
            else:
                self.txt_resultado.insert("1.0", "[No se encontró ningún mensaje oculto o la imagen fue alterada]")
            
            self.txt_resultado.configure(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo extraer el mensaje: {e}")

# --- Ejecutar la aplicación ---
if __name__ == "__main__":
    os.makedirs("imagenes_prueba", exist_ok=True)
    os.makedirs("imagenes_infectadas", exist_ok=True)
    
    app = AppEsteganografia()
    app.mainloop()