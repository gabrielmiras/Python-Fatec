import mysql.connector
import tkinter as tk
from tkinter import messagebox

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "sua_senha",
    "database": "presencas_db"
}

def iniciar_banco():
    conexao_root = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )
    cursor_root = conexao_root.cursor()
    cursor_root.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
    cursor_root.close()
    conexao_root.close()

    conexao = mysql.connector.connect(**DB_CONFIG)
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS presencas (
            id INT AUTO_INCREMENT PRIMARY KEY,
            participante VARCHAR(255) NOT NULL,
            origem VARCHAR(255) NOT NULL
        )
    """)
    conexao.commit()
    cursor.close()
    conexao.close()

def registrar_presenca():
    participante = entrada_participante.get().strip()
    origem = entrada_origem.get().strip()
    
    if not participante or not origem:
        messagebox.showwarning("Atenção", "Preencha o nome do participante e a origem/turma!")
        return

    conexao = mysql.connector.connect(**DB_CONFIG)
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO presencas (participante, origem) VALUES (%s, %s)",
        (participante, origem)
    )
    conexao.commit()
    cursor.close()
    conexao.close()

    entrada_participante.delete(0, tk.END)
    entrada_origem.delete(0, tk.END)
    exibir_presencas()

def exibir_presencas():
    lista_presencas.delete(0, tk.END)
    conexao = mysql.connector.connect(**DB_CONFIG)
    cursor = conexao.cursor()
    cursor.execute("SELECT id, participante, origem FROM presencas ORDER BY id DESC")
    registros = cursor.fetchall()
    cursor.close()
    conexao.close()

    for id_reg, participante, origem in registros:
        lista_presencas.insert(tk.END, f"[{id_reg}] {participante} ({origem})")

iniciar_banco()

janela = tk.Tk()
janela.title("Presença no Evento - Tkinter + MySQL")
janela.geometry("410x360")
janela.configure(bg="#E0F7FA")

tk.Label(
    janela,
    text="Participante:",
    font=("Arial", 10, "bold"),
    bg="#E0F7FA",
    fg="#006064"
).pack(anchor="w", padx=30, pady=(15, 2))

entrada_participante = tk.Entry(janela, width=42, font=("Arial", 10))
entrada_participante.pack(padx=30, pady=2)

tk.Label(
    janela,
    text="Turma / Curso / E-mail:",
    font=("Arial", 10, "bold"),
    bg="#E0F7FA",
    fg="#006064"
).pack(anchor="w", padx=30, pady=(8, 2))

entrada_origem = tk.Entry(janela, width=42, font=("Arial", 10))
entrada_origem.pack(padx=30, pady=2)

tk.Button(
    janela,
    text="Confirmar Presença",
    command=registrar_presenca,
    font=("Arial", 10, "bold"),
    bg="#00838F",
    fg="white",
    width=20
).pack(pady=12)

lista_presencas = tk.Listbox(janela, width=48, height=9, font=("Arial", 9))
lista_presencas.pack(padx=30, pady=(0, 12))

exibir_presencas()
janela.mainloop()