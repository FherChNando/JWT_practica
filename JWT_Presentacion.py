import jwt
import time
import tkinter as tk
from tkinter import messagebox

# -------------------------------
# Datos del estudiante
# -------------------------------
payload = {
    "carnet": "202300123",        # Cambia por tu carnet
    "nombre": "Oscar Fernando Chali Tzaj",  # Cambia por tu nombre completo
    "curso": "Seguridad Informática",
    "seccion": "A"
}

SECRET_KEY = "mi_clave_secreta"
token = None
exp_seconds = 15   # tiempo de expiración

# -------------------------------
# Funciones
# -------------------------------
def generar_token():
    global token, payload
    payload["exp"] = time.time() + exp_seconds
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    # Mostrar token en pantalla
    lbl_token.config(text=f"🔑 Token generado:\n{token}")
    countdown(exp_seconds)  # iniciar conteo al generar token

def validar_correcto():
    global token
    if not token:
        messagebox.showerror("Error", "Primero genera un token")
        return
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        info = (f"Carnet: {decoded['carnet']}\n"
                f"Nombre: {decoded['nombre']}\n"
                f"Curso: {decoded['curso']}\n"
                f"Sección: {decoded['seccion']}")
        messagebox.showinfo("✅ JWT Válido", info)
    except jwt.ExpiredSignatureError:
        messagebox.showerror("❌ Error", "El JWT ha expirado")
    except jwt.InvalidTokenError as e:
        messagebox.showerror("Error", f"Validación fallida: {str(e)}")

def countdown(t):
    """Muestra un conteo regresivo en pantalla"""
    if t > 0:
        lbl_countdown.config(text=f"⏳ El token expira en {t} segundos...")
        root.after(1000, countdown, t-1)
    else:
        lbl_countdown.config(text="❌ El token ha expirado")

# -------------------------------
# Interfaz gráfica
# -------------------------------
root = tk.Tk()
root.title("🔐 Presentación JWT - Seguridad Informática")
root.geometry("700x400")
root.configure(bg="#f0f0f0")

# Título
tk.Label(root, text="Administración de JWT", 
         font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#2c3e50").pack(pady=20)

# Botones
btn1 = tk.Button(root, text="Generar Token", command=generar_token, 
                 width=30, height=2, bg="#27ae60", fg="white", font=("Arial", 12, "bold"))
btn1.pack(pady=10)

btn2 = tk.Button(root, text="Validar con clave correcta", command=validar_correcto, 
                 width=30, height=2, bg="#2980b9", fg="white", font=("Arial", 12, "bold"))
btn2.pack(pady=10)

# Label para mostrar el token
lbl_token = tk.Label(root, text="", font=("Arial", 10), wraplength=650, justify="center", bg="#f0f0f0", fg="#2c3e50")
lbl_token.pack(pady=15)

# Label para conteo regresivo
lbl_countdown = tk.Label(root, text="", font=("Arial", 14, "bold"), fg="#e74c3c", bg="#f0f0f0")
lbl_countdown.pack(pady=15)

root.mainloop()

