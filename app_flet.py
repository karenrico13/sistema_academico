import flet as ft

from logica import (
    buscar_estudiante,
    validar_nota,
    validar_asistencia,
    calcular_estado,
    ASIGNATURAS
)


def main(page: ft.Page):

    page.title = "Sistema Académico"

    page.theme_mode = ft.ThemeMode.DARK

    page.window_width = 500

    page.window_height = 700

    titulo = ft.Text(
        "Sistema Académico",
        size=30,
        weight="bold"
    )

    documento = ft.TextField(
        label="Documento"
    )

    nombre = ft.TextField(
        label="Nombre",
        disabled=True
    )

    materia = ft.Dropdown(
        label="Materia",
        options=[
            ft.dropdown.Option(x)
            for x in ASIGNATURAS
        ],
        disabled=True
    )

    nota1 = ft.TextField(
        label="Nota 1",
        disabled=True
    )

    nota2 = ft.TextField(
        label="Nota 2",
        disabled=True
    )

    nota3 = ft.TextField(
        label="Nota 3",
        disabled=True
    )

    asistencia = ft.TextField(
        label="Asistencia",
        disabled=True
    )

    resultado = ft.Text(
        ""
    )


    def habilitar(valor):

        materia.disabled = not valor

        nota1.disabled = not valor

        nota2.disabled = not valor

        nota3.disabled = not valor

        asistencia.disabled = not valor


    def buscar_click(e):

        estudiante = buscar_estudiante(
            documento.value
        )

        if estudiante:

            nombre.value = estudiante

            resultado.value = "Estudiante encontrado"

            resultado.color = "green"

            habilitar(True)

        else:

            nombre.value = ""

            resultado.value = "No encontrado"

            resultado.color = "red"

            habilitar(False)

        page.update()


    def calcular_click(e):

        if not validar_nota(nota1.value):

            resultado.value = "Nota 1 inválida"

            resultado.color = "orange"

            page.update()

            return

        if not validar_nota(nota2.value):

            resultado.value = "Nota 2 inválida"

            resultado.color = "orange"

            page.update()

            return

        if not validar_nota(nota3.value):

            resultado.value = "Nota 3 inválida"

            resultado.color = "orange"

            page.update()

            return

        if not validar_asistencia(asistencia.value):

            resultado.value = "Asistencia inválida"

            resultado.color = "orange"

            page.update()

            return

        promedio, mensaje, color = calcular_estado(
            [
                float(nota1.value),
                float(nota2.value),
                float(nota3.value)
            ],
            float(asistencia.value)
        )

        resultado.value = (
            f"Promedio: {promedio:.2f} - {mensaje}"
        )

        resultado.color = color

        page.update()


    def limpiar_click(e):

        documento.value = ""

        nombre.value = ""

        materia.value = None

        nota1.value = ""

        nota2.value = ""

        nota3.value = ""

        asistencia.value = ""

        resultado.value = ""

        habilitar(False)

        page.update()


    btn_buscar = ft.ElevatedButton(
        "Buscar Estudiante",
        on_click=buscar_click
    )

    btn_calcular = ft.ElevatedButton(
        "Calcular",
        on_click=calcular_click
    )

    btn_limpiar = ft.ElevatedButton(
        "Limpiar",
        on_click=limpiar_click
    )

    page.add(
        titulo,
        documento,
        btn_buscar,
        nombre,
        materia,
        nota1,
        nota2,
        nota3,
        asistencia,
        btn_calcular,
        btn_limpiar,
        resultado
    )


ft.app(target=main)