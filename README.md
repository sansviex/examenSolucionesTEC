# 🛡️ Proyecto de Esteganografía LSB (Taller 9)

**Materia:** Soluciones Tecnológicas en un Contexto Social  
**Universidad:** Universidad Francisco de Paula Santander (UFPS)  
**Presentado a:** Ing. Dioselina Murillo Rodriguez  
**Desarrollado por:** Giovanny Muñoz Mendez y Edwin Camilo Garcia Garzon  

---

## 📌 Descripción del Proyecto
Esta es una herramienta gráfica desarrollada en Python que demuestra el funcionamiento de la **Esteganografía** mediante la alteración del Bit Menos Significativo (LSB). Permite ocultar texto plano (e incluso enlaces web) dentro de los píxeles de una imagen `.png` sin alterar su apariencia visual, demostrando cómo se pueden evadir controles de seguridad tradicionales.

---

## ⚙️ Requisitos Previos
Para ejecutar este proyecto en su máquina, asegúrese de tener instalado:
* **Python 3.x** (Recomendado 3.10 o superior).
* Git (Para clonar el repositorio).

---

## 🚀 Instrucciones de Ejecución

Siga estos pasos en su terminal (Símbolo del sistema o PowerShell) para probar la herramienta:

### 1. Clonar el repositorio
```bash
git clone [https://github.com/sansviex/examenSolucionesTEC.git](https://github.com/sansviex/examenSolucionesTEC.git)
cd examenSolucionesTEC

```

### 2. Crear y activar un entorno virtual (Recomendado)

Para no interferir con las librerías globales de su sistema, cree un entorno virtual:

**En Windows:**

```bash
python -m venv venv
.\venv\Scripts\activate

```

**En Linux/Mac:**

```bash
python3 -m venv venv
source venv/bin/activate

```

### 3. Instalar las dependencias

El proyecto requiere tres librerías fundamentales (`stegano`, `customtkinter` y `Pillow`):

```bash
pip install stegano customtkinter Pillow

```

### 4. Ejecutar la aplicación

```bash
python app.py

```

---

## 💡 Guía de Uso Rápido

1. **Para Inyectar un mensaje:**
* Vaya a la pestaña "Inyectar Mensaje".
* Seleccione una imagen en formato **.PNG** (El programa creará automáticamente la carpeta `imagenes_prueba` si desea colocar sus imágenes allí).
* Escriba su mensaje secreto y haga clic en "Inyectar y Guardar".


2. **Para Extraer un mensaje:**
* Vaya a la pestaña "Extraer Mensaje".
* Seleccione la imagen modificada.
* Haga clic en "Extraer Mensaje".
* *✨ Funcionalidad extra:* Si el mensaje oculto detectado es una URL (ej. `https://...`), el sistema le preguntará si desea abrirla directamente en su navegador web.



```

```
# 🛡️ Proyecto de Esteganografía LSB (Taller 9)

**Materia:** Soluciones Tecnológicas en un Contexto Social  
**Universidad:** Universidad Francisco de Paula Santander (UFPS)  
**Presentado a:** Ing. Dioselina Murillo Rodriguez  
**Desarrollado por:** Giovanny Muñoz Mendez y Edwin Camilo Garcia Garzon  

---

## 📌 Descripción del Proyecto
Esta es una herramienta gráfica desarrollada en Python que demuestra el funcionamiento de la **Esteganografía** mediante la alteración del Bit Menos Significativo (LSB). Permite ocultar texto plano (e incluso enlaces web) dentro de los píxeles de una imagen `.png` sin alterar su apariencia visual, demostrando cómo se pueden evadir controles de seguridad tradicionales.

---

## ⚙️ Requisitos Previos
Para ejecutar este proyecto en su máquina, asegúrese de tener instalado:
* **Python 3.x** (Recomendado 3.10 o superior).
* Git (Para clonar el repositorio).

---

## 🚀 Instrucciones de Ejecución

Siga estos pasos en su terminal (Símbolo del sistema o PowerShell) para probar la herramienta:

### 1. Clonar el repositorio
```bash
git clone https://github.com/sansviex/examenSolucionesTEC.git
cd examenSolucionesTEC

### 2. Crear y activar un entorno virtual (Recomendado)

Para no interferir con las librerías globales de su sistema, cree un entorno virtual:

**En Windows:**

```bash
python -m venv venv
.\venv\Scripts\activate

```

**En Linux/Mac:**

```bash
python3 -m venv venv
source venv/bin/activate

```

### 3. Instalar las dependencias

El proyecto requiere tres librerías fundamentales (`stegano`, `customtkinter` y `Pillow`):

```bash
pip install stegano customtkinter Pillow

```

### 4. Ejecutar la aplicación

```bash
python app.py

```

---

## 💡 Guía de Uso Rápido

1. **Para Inyectar un mensaje:**
* Vaya a la pestaña "Inyectar Mensaje".
* Seleccione una imagen en formato **.PNG** (El programa creará automáticamente la carpeta `imagenes_prueba` si desea colocar sus imágenes allí).
* Escriba su mensaje secreto y haga clic en "Inyectar y Guardar".


2. **Para Extraer un mensaje:**
* Vaya a la pestaña "Extraer Mensaje".
* Seleccione la imagen modificada.
* Haga clic en "Extraer Mensaje".
* *✨ Funcionalidad extra:* Si el mensaje oculto detectado es una URL (ej. `https://...`), el sistema le preguntará si desea abrirla directamente en su navegador web.
