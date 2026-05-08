import customtkinter as ctk

import config

from components.display import create_display
from components.buttons import create_btn

app = ctk.CTk()

app.geometry("320x500")
app.title("Calculadora")

entrada = create_display(app)

create_btn(app, entrada)

app.mainloop()