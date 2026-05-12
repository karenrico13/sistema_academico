import customtkinter as ctk

from logica import (
    buscar_estudiante,
    validar_nota,
    validar_asistencia,
    calcular_estado,
    ASIGNATURAS
)

ctk.set_appearance_mode("dark")

ventana = ctk.CTk()

ventana.title("Sistema Académico")

ventana.geometry("500x650")


titulo = ctk.CTkLabel(
    ventana,
    text="Sistema Académico",
    font=("Arial", 24, "bold")
)

titulo.pack(pady=20)


label_doc = ctk.CTkLabel(
    ventana,
    text="Documento"
)

label_doc.pack()

entry_doc = ctk.CTkEntry(
    ventana,
    width=250
)

entry_doc.pack(pady=5)


label_nombre = ctk.CTkLabel(
    ventana,
    text="Nombre"
)

label_nombre.pack()

entry_nombre = ctk.CTkEntry(
    ventana,
    width=250,
    state="disabled"
)

entry_nombre.pack(pady=5)


label_materia = ctk.CTkLabel(
    ventana,
    text="Materia"
)

label_materia.pack()

combo_materia = ctk.CTkComboBox(
    ventana,
    values=ASIGNATURAS,
    state="disabled",
    width=250
)

combo_materia.pack(pady=5)


frame_notas = ctk.CTkFrame(
    ventana
)

frame_notas.pack(pady=10)

n1 = ctk.CTkEntry(
    frame_notas,
    placeholder_text="N1",
    width=60,
    state="disabled"
)

n1.pack(side="left", padx=5)

n2 = ctk.CTkEntry(
    frame_notas,
    placeholder_text="N2",
    width=60,
    state="disabled"
)

n2.pack(side="left", padx=5)

n3 = ctk.CTkEntry(
    frame_notas,
    placeholder_text="N3",
    width=60,
    state="disabled"
)

n3.pack(side="left", padx=5)


label_asistencia = ctk.CTkLabel(
    ventana,
    text="Asistencia"
)

label_asistencia.pack()

entry_asistencia = ctk.CTkEntry(
    ventana,
    width=250,
    state="disabled"
)

entry_asistencia.pack(pady=5)


lbl_resultado = ctk.CTkLabel(
    ventana,
    text="",
    font=("Arial", 18, "bold")
)

lbl_resultado.pack(pady=20)


def habilitar_formulario(habilitar):

    estado = "normal" if habilitar else "disabled"

    combo_materia.configure(state=estado)

    n1.configure(state=estado)

    n2.configure(state=estado)

    n3.configure(state=estado)

    entry_asistencia.configure(state=estado)

    btn_calcular.configure(state=estado)


def buscar():

    documento = entry_doc.get()

    nombre = buscar_estudiante(documento)

    if nombre:

        entry_nombre.configure(state="normal")

        entry_nombre.delete(0, "end")

        entry_nombre.insert(0, nombre)

        entry_nombre.configure(state="disabled")

        lbl_resultado.configure(
            text="Estudiante encontrado",
            text_color="green"
        )

        habilitar_formulario(True)

    else:

        lbl_resultado.configure(
            text="Estudiante no encontrado",
            text_color="red"
        )

        habilitar_formulario(False)


btn_buscar = ctk.CTkButton(
    ventana,
    text="Buscar Estudiante",
    command=buscar
)

btn_buscar.pack(pady=10)


def calcular():

    nota1 = n1.get()

    nota2 = n2.get()

    nota3 = n3.get()

    asistencia = entry_asistencia.get()

    if not validar_nota(nota1):

        lbl_resultado.configure(
            text="Nota 1 inválida",
            text_color="orange"
        )

        return

    if not validar_nota(nota2):

        lbl_resultado.configure(
            text="Nota 2 inválida",
            text_color="orange"
        )

        return

    if not validar_nota(nota3):

        lbl_resultado.configure(
            text="Nota 3 inválida",
            text_color="orange"
        )

        return

    if not validar_asistencia(asistencia):

        lbl_resultado.configure(
            text="Asistencia inválida",
            text_color="orange"
        )

        return

    promedio, mensaje, color = calcular_estado(
        [float(nota1), float(nota2), float(nota3)],
        float(asistencia)
    )

    lbl_resultado.configure(
        text=f"Promedio: {promedio:.2f} - {mensaje}",
        text_color=color
    )


btn_calcular = ctk.CTkButton(
    ventana,
    text="Calcular",
    command=calcular,
    state="disabled"
)

btn_calcular.pack(pady=10)


def limpiar():

    entry_doc.delete(0, "end")

    entry_nombre.configure(state="normal")

    entry_nombre.delete(0, "end")

    entry_nombre.configure(state="disabled")

    n1.delete(0, "end")

    n2.delete(0, "end")

    n3.delete(0, "end")

    entry_asistencia.delete(0, "end")

    lbl_resultado.configure(text="")

    habilitar_formulario(False)


btn_limpiar = ctk.CTkButton(
    ventana,
    text="Ingresar Datos Nuevos",
    command=limpiar
)

btn_limpiar.pack(pady=10)


ventana.mainloop()