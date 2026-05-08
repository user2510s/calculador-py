import customtkinter as ctk

from functions.calculator import (
    sum,
    calcular,
    limpar
)

def create_btn(app, entrada):

    btn_clear = ctk.CTkButton(
        app,
        text="Limpar",
        height=50,
        font=("Arial", 20),
        fg_color="#f85f00",
        hover_color="#943a02",
        command=lambda: limpar(entrada)
    )

    btn_clear.pack(fill="x", padx=20, pady=(0, 10))

    frame = ctk.CTkFrame(app)
    frame.pack(expand=True, fill="both", padx=10, pady=10)

    btns = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"],
    ]

    for lines in range(4):
        frame.rowconfigure(lines, weight=1)

    for coluns in range(4):
        frame.columnconfigure(coluns, weight=1)

    for i, line in enumerate(btns):
        for j, text in enumerate(line):

            if text == "=":
                comando = lambda: calcular(input)
            else:
                comando = lambda t=text: sum(t, input)

            botao = ctk.CTkButton(
                frame,
                text=text,
                font=("Arial", 24),
                corner_radius=20,
                command=comando
            )

            botao.grid(
                row=i,
                column=j,
                sticky="nsew",
                padx=5,
                pady=5
            )