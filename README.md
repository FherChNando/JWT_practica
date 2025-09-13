# 🔐 Administrador de JWT con Interfaz Gráfica en Python  

Este proyecto es una aplicación en **Python** que utiliza **JWT (JSON Web Tokens)** y una interfaz gráfica desarrollada con **Tkinter** para demostrar la generación, validación y expiración de tokens.  

Es ideal como **proyecto académico** para la materia **Seguridad Informática**.  

---

## 🚀 Funcionalidades  

- ✅ **Generar Token JWT** con datos de un estudiante (carnet, nombre, curso y sección).  
- ✅ **Validar Token** con la clave secreta configurada.  
- ✅ **Expiración automática** del token con un **conteo regresivo en pantalla**.  
- ✅ **Interfaz gráfica amigable** con botones y notificaciones emergentes.  

---

## 📂 Estructura del proyecto  

```
📦 jwt-tkinter-app
 ┣ 📜 app.py        # Código principal de la aplicación
 ┣ 📜 README.md     # Documentación del proyecto
```

---

## 🛠️ Requisitos  

Antes de ejecutar el proyecto, asegúrate de tener instalado:  

- Python 3.8+  
- Librerías necesarias:  

```bash
pip install pyjwt
```

---

## ▶️ Ejecución  

1. Clona o descarga el repositorio.  
2. Abre una terminal en la carpeta del proyecto.  
3. Ejecuta:  

```bash
python app.py
```

---

## 🖥️ Uso de la aplicación  

1. Haz clic en **"Generar Token"** → se muestra en pantalla el token creado y un conteo regresivo de 15 segundos.  
2. Haz clic en **"Validar con clave correcta"** → si el token es válido y no ha expirado, se muestran los datos del estudiante.  
3. Una vez pasado el tiempo de expiración, el sistema notificará que el token ha caducado.  

---

## ⚙️ Configuración  

Puedes personalizar el archivo `app.py` modificando:  

- **Datos del estudiante** en el diccionario `payload`:  

```python
payload = {
    "carnet": "202300123",
    "nombre": "Oscar Fernando Chali Tzaj",
    "curso": "Seguridad Informática",
    "seccion": "A"
}
```

- **Clave secreta** para firmar el token:  

```python
SECRET_KEY = "mi_clave_secreta"
```

- **Tiempo de expiración del token** (en segundos):  

```python
exp_seconds = 15
```

---

## 📸 Vista previa  

La aplicación muestra una interfaz similar a esta:  

- Botón **Generar Token**  
- Botón **Validar con clave correcta**  
- Área para mostrar el **token generado**  
- Etiqueta con el **conteo regresivo**  

---

## 📚 Créditos  

Proyecto desarrollado como demostración académica para **Seguridad Informática**.  

👨‍💻 Autor: *Oscar Fernando Chali Tzaj*  
📘 Curso: *Seguridad Informática – Sección A*  
