import customtkinter as ctk

def create_display(app):
    entrada = ctk.CTkEntry(
        app,
        height=70,
        font=("Arial", 32),
        justify="right"
    )

    entrada.pack(fill="x", padx=20, pady=20)

    return entrada