import flet as ft
def main(page:ft.Page):
    page.title = "Hola"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    
txt_number = ft.TextField(value = "0", text_align = ft.TextAlign.RIGHT, width = 100)

def restar(e):
    txt_number.value =  str(int(txt_number.value)-1)
     
def sumar(e):
    txt_number.value =  str(int(txt_number.value)+1)


ft.app(target=main)

