from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import re
import time
from playwright.sync_api import sync_playwright
from TikTokApi import TikTokApi
import asyncio
import os
from transformers import pipeline



color_fondo = "#295571"
ventana = Tk()
ventana.title("App Scrapper &  Dectector")

ancho_ventana = 900
alto_ventana = 650


ancho_pantalla = ventana.winfo_screenwidth()
alto_pantalla = ventana.winfo_screenheight()


x = (ancho_pantalla // 2) - (ancho_ventana // 2)
y = int((alto_pantalla // 2.5)) - (alto_ventana // 2)

ventana.geometry(f'{ancho_ventana}x{alto_ventana}+{x}+{y}')

ventana.resizable(True, True)
ventana.minsize(800, 600) 


try:
    img_original_pil = Image.open("../Imagenes/Tikto.jpeg")
    
    fondo_label = Label(ventana)
    fondo_label.place(x=0, y=0, relwidth=1, relheight=1)
    fondo_label.lower()

    def redimensionar_fondo(event):
        img_redimensionada = img_original_pil.resize((event.width, event.height), Image.LANCZOS)
        
        fondo_label.photo = ImageTk.PhotoImage(img_redimensionada)
        fondo_label.config(image=fondo_label.photo)

    ventana.bind("<Configure>", redimensionar_fondo)
except FileNotFoundError:
    print("Error: No se encontró el archivo 'TikTok.jpeg'.")
    
fondo_label.lower()
################################################################
#                     LOGOS                                    #
################################################################
try:
    img_logo_pil = Image.open("../Imagenes/pythonLogo.jpeg") 
    img_logo_pil = img_logo_pil.resize((150, 160)) 
    photo_logo = ImageTk.PhotoImage(img_logo_pil)
    logo_label = Label(ventana, image=photo_logo, bg=color_fondo) 
    logo_label.place(relx=0.011, rely=0.04) 
except FileNotFoundError:
    print("Error: No se encontró el archivo 'python_logo.png'")
try:
    img_logo_pil2 = Image.open("../Imagenes/EPN.png") 
    img_logo_pil2 = img_logo_pil2.resize((150, 160)) 
    photo_logo2 = ImageTk.PhotoImage(img_logo_pil2)
    logo_label2 = Label(ventana, image=photo_logo2, bg=color_fondo) 
    logo_label2.place(relx=0.817, rely=0.04) 
except FileNotFoundError:
    print("Error: No se encontró el archivo 'python_logo.png'")


text2 = Label(ventana,text="Project V1")

text2.place(relx=0.51, rely=0.17, anchor='center',width=600, height=190)
text2.config(font=("Britannic Bold",60,"normal"), fg='white',bg="#295571")

text1 = Label(ventana,text="Instrucciones | Observaciones:\n1.- Tener cerrado pestañas de TikTok\n2.- Leer los mensajes de las ventanas emergentes\n3.- Las casillas rojas son botones que puedes usar\n4.- La búsqueda con IA no tomara en cuenta tus palabras de odio.")

text1.place(relx=0.5, rely=0.35, anchor='center', width=880)
text1.config(font=("Britannic Bold",12,"normal"), fg='white',bg=color_fondo,justify=LEFT,)



text3 = Label(ventana,text="Ingresa el id o Link del video de TikTok, caso contrario déjalo en blanco para tomar los 10 videos mas populares. \n Ejemplo del link: https://www.tiktok.com/@worldwise14/video/7519149704454671647")
text3.place(relx=0.5, rely=0.52, anchor='center', width=880)
text3.config(font=("Britannic Bold",12,"normal"), fg='white',bg=color_fondo)



placeholderVideo = "Id o Link del video"
placeholder_color = "grey"
texto_real_color = "white"

# --- Funciones para manejar los eventos ---

def on_entry_click(event):
    if linkVideo.get() == placeholderVideo:
        linkVideo.delete(0, "end")  # Borra todo el texto
        linkVideo.config(fg=texto_real_color) # Cambia el color del texto a blanco

def on_focus_out(event):
    if linkVideo.get() == "":
        linkVideo.insert(0, placeholderVideo) # Vuelve a poner el placeholder
        linkVideo.config(fg=placeholder_color) # Vuelve a poner el color gris


linkVideo = Entry(
    ventana,
    highlightbackground="#2D9C95",
    highlightcolor="#F81157",
    highlightthickness=2,
    font=("Britannic Bold", 15, "normal"),
    bg=color_fondo,
    border=5,
    fg=placeholder_color  
)

linkVideo.place(relx=0.02, rely=0.6, relwidth=0.96, height=50)
linkVideo.insert(0, placeholderVideo)
linkVideo.bind('<FocusIn>', on_entry_click)
linkVideo.bind('<FocusOut>',on_focus_out)






color_original_bg = "#76253D"  
color_hover_bg = "#F17DA0"     
color_original_fg = "white"   
color_hover_fg = "black"      


def on_enter(event, button):
    button.config(background=color_hover_bg, foreground=color_hover_fg)

def on_leave(event, button):
    button.config(background=color_original_bg, foreground=color_original_fg)


changeWords = Button(
    ventana,
    text="Agregar/Cambiar palabras de odio buscadas",
    font=("Britannic Bold", 13, "normal"),
    fg=color_original_fg,
    bg=color_original_bg,
    relief="flat",          
    borderwidth=0,
    highlightthickness=0,   
    activebackground="#FF5733", 
    activeforeground="white"
)

generar = Button(
    ventana,
    text="Extraer Comentarios",
    font=("Britannic Bold", 13, "normal"),
    fg=color_original_fg,
    bg=color_original_bg,
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    activebackground="#33A1FF",
    activeforeground="white"
)

busquedaPatron = Button(
    ventana,
    text="Realizar búsqueda de palabras de odio",
    font=("Britannic Bold", 13, "normal"),
    fg=color_original_fg,
    bg=color_original_bg,
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    activebackground="#33A1FF",
    activeforeground="white"

)

generar.place(relx=0.22, rely=0.77, anchor='center', width=200, height=40)
changeWords.place(relx=0.75, rely=0.77, anchor='center', width=350, height=40)
busquedaPatron.place(relx=0.3, rely=0.9, anchor='center', width=350, height=40)

changeWords.bind("<Enter>", lambda event: on_enter(event, changeWords))
changeWords.bind("<Leave>", lambda event: on_leave(event, changeWords))

generar.bind("<Enter>", lambda event: on_enter(event, generar))
generar.bind("<Leave>", lambda event: on_leave(event, generar))

busquedaPatron.bind("<Enter>", lambda event: on_enter(event, busquedaPatron))
busquedaPatron.bind("<Leave>", lambda event: on_leave(event, busquedaPatron))


def obtenerParametros():
    texto_video = linkVideo.get()
    patron_id_video = re.compile(r"(\d{18,19})")
    coincidencia = patron_id_video.search(texto_video)
    if coincidencia:
        video_id = coincidencia.group(1)
        messagebox.showinfo("Enlace exitoso", f"Enlace válido. ID del video extraído: {video_id}")
        return video_id
    else:
        if texto_video != "" and texto_video != placeholderVideo:
            messagebox.showerror("Error de Enlace", "El enlace de TikTok no parece ser válido. Se usaran los 10 videos mas populares")
        return ""
#################################################################################################
###                                        PROGRAMA SCRAPPER                                  ###
#################################################################################################       
def obtener_mstoken():
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        page = context.new_page()
        try:
            page.goto(url="https://www.tiktok.com/", timeout=6000)
        except TimeoutError:   
            messagebox.showerror("Error MsToken", f"Una posible solución es intentarlo de nuevo, Error: {e}")   
        except Exception as e: 
            message= f"No se pudo navegar. {e}"
            messagebox.showerror("Error MsToken", f"No se pudo navegar por TikTok: {e}")
            browser.close()
            return None

        try:
            cookies = context.cookies()
            for cookie in cookies:
                if cookie["name"] == "msToken":
                    token = cookie
                    mstokenPlano = token["value"]
                    if mstokenPlano:
                        message = "\nSe encontró el token necesario para la automatización"
                        messagebox.showinfo("MsToken exitoso", f"{message}")
                        return mstokenPlano        
        except Exception as e:
            message= f"No se pudo obtener el token {e}"
            messagebox.showerror("Error MsToken", f"{message}")
            return None
        finally:
            browser.close()

async def scrapper(ms_token, idt = None):
    lista = []
    async with TikTokApi() as api:
        await api.create_sessions(ms_tokens=[ms_token], num_sessions=1, sleep_after=3, browser=os.getenv("TIKTOK_BROWSER", "chromium"), headless=False)
        if idt:
            async for comment in api.video(id=idt).comments(count=40):    
                try:
                    if comment.text != None and len(comment.text) < 200:
                        lista.append(comment.as_dict)
                except Exception as e:
                    if "None -> TikTok returned an empty response." in str(e):
                        messagebox.showerror("Error Scrapping", f"{e}")
                        return None
        else:
            async for video in api.trending.videos(count=10):
                try:
                    async for comment in video.comments(count=10):
                        if comment.text != None and len(comment.text) < 200:
                            lista.append(comment.as_dict)    
                except Exception as e:
                    if "None -> TikTok returned an empty response." in str(e):
                        messagebox.showerror("Error Scrapping", f"{e}")
                        return None
        return lista


def extraccionComentarios():
    listaComentarios = []
    texto_video =  obtenerParametros()
    messagebox.showwarning("MsToken", f"Obteniendo msToken de forma automática")
    ms_Token  = obtener_mstoken()
    if ms_Token != None:
        messagebox.showinfo("Información", f"Se abrirá un navegador y se obtendrá los comentarios.\n Durante el proceso no lo cierres porque automáticamente\n se cerrara cuando el proceso finalice. ")
        if texto_video == "":
            try:
                listaComentarios = asyncio.run(scrapper(ms_Token))
                messagebox.showinfo("MsToken", f"Extracción exitosa")
            except Exception as e:
                messagebox.showerror("Scrap Error", f"{e}")
            
        else:
            try:
                listaComentarios = asyncio.run(scrapper(ms_Token, str(texto_video)))  
                messagebox.showinfo("MsToken", f"Extracción exitosa")
            except Exception as e:
                messagebox.showerror("Scrap Error", f"{e}")

        with open("ComentariosConAutor.txt", "w", encoding="utf-8") as archivo:
            for comment in listaComentarios:
                index = str(comment["share_info"]['desc']).rfind(":")
                comentario = str(comment["share_info"]['desc'])[index+1:]
                archivo.write(str(comment["user"]['unique_id'])+": "+comentario+"\n")

#############################################################
#      Ventanas emergentes de mensajes odio/Ejecutar algoritmo
#############################################################
def abrir_ventana_palabras():
    """
    Crea y configura una nueva ventana para editar la lista de palabras de odio.
    (Versión corregida para mostrar todos los widgets)
    """
    # 1. Crear la ventana secundaria (Toplevel)
    ventana_palabras = Toplevel(ventana)
    ventana_palabras.title("Gestionar Palabras de Odio")
    ventana_palabras.geometry("500x400")
    ventana_palabras.minsize(400, 300) # Un tamaño mínimo para que no se deforme
    
    ventana_palabras.transient(ventana)
    ventana_palabras.grab_set()

    frame_botones = Frame(ventana_palabras)
    frame_botones.pack(pady=10, padx=10, fill='x') 

    frame_editor = Frame(ventana_palabras)
    frame_editor.pack(pady=5, padx=10, fill='both', expand=True) 

    scrollbar = Scrollbar(frame_editor)
    scrollbar.pack(side=RIGHT, fill=Y) 

    editor_palabras = Text(
        frame_editor,
        wrap="word",
        font=("Arial", 12),
        yscrollcommand=scrollbar.set 
    )
    editor_palabras.pack(side=LEFT, fill=BOTH, expand=True) 


    scrollbar.config(command=editor_palabras.yview)
    

    btn_cargar = Button(
        frame_botones,
        text="Cargar Palabras",
        command=lambda: cargar_palabras(editor_palabras)
    )
    btn_cargar.pack(side=LEFT, padx=10) 
    btn_guardar = Button(
        frame_botones,
        text="Guardar Cambios",
        command=lambda: guardar_palabras(editor_palabras)
    )
    btn_guardar.pack(side=LEFT, padx=10) 
    
    cargar_palabras(editor_palabras)

def cargar_palabras(editor_widget):

    try:
        with open("Patron.txt", "r", encoding="utf-8") as archivo:
            palabras = archivo.read()
            editor_widget.delete("1.0", "end")
            editor_widget.insert("1.0", palabras)
            messagebox.showinfo("Operación Exitosa", "Palabras cargadas desde Patron.txt")
            print("✅ Palabras cargadas desde Patron.txt")
            
    except FileNotFoundError:
        messagebox.showerror("Error", "\'Patron.txt\' no encontrado. El editor estará vacío.")

def guardar_palabras(editor_widget):
    contenido = editor_widget.get("1.0", "end-1c") 
    try:
        with open("Patron.txt", "w", encoding="utf-8") as archivo:
            archivo.write(contenido)
        messagebox.showinfo("Guardado", "La lista de palabras se ha guardado correctamente.")
        
    except Exception as e:
        messagebox.showerror("Error al Guardar", f"No se pudo guardar el archivo.\nError: {e}")


def abrir_ventana_algoritmos():
    """
    Crea y configura una nueva ventana para editar la lista de palabras de odio.
    (Versión corregida para mostrar todos los widgets)
    """
    try:
        ventana_algoritmos = Toplevel(ventana)
        ventana_algoritmos.title("Elegir algoritmo")
        ventana_algoritmos.geometry("380x50")
        ventana_algoritmos.minsize(400, 50) 
        
        ventana_algoritmos.transient(ventana)
        ventana_algoritmos.grab_set()

        frame_botones = Frame(ventana_algoritmos)

        frame_botones.pack(pady=10, padx=10, fill='x') 
    

        btn_boyer = Button(
            frame_botones,
            text="Boyer Moore",
            bg=color_original_bg,
            fg= "white",
            command=lambda: buscarPatronesOdioBoyer() 
        )
        btn_boyer.pack(side=LEFT, padx=10) 

        btn_kmp = Button(
            frame_botones,
            text="KMP",
            bg=color_original_bg,
            fg= "white",
            command=lambda: buscarPatronesOdioKMP()
        )
        btn_kmp.pack(side=LEFT, padx=10) 

        btn_ia = Button(
            frame_botones,
            text="Con IA(DistilBERT)",
            bg=color_original_bg,
            fg= "white",
            command=lambda: buscarPatronesOdioIA()
        )
        btn_ia.pack(side=LEFT, padx=10) 
    except FileNotFoundError:
        messagebox.showerror("Error", "\'ComentariosConAutor.txt\' no encontrado. Debes presionar extraer comentarios.")

#############################################################
#       Booyer
#############################################################
def find_boyer_moore(T, P):
    n, m = len(T), len(P)  # tamaños para T y P

    if m == 0:  # búsqueda de un string vacío
        return 0

    last = {}  # instanciar el diccionario last

    for k in range(m):
        last[P[k]] = k  # en el diccionario la última ocurrencia de cada
                        # elemento en P se sobrescribe

    i = m - 1  # índice en T para empezar la comparación
    k = m - 1  # último índice en P para empezar la comparación

    while i < n:
        if T[i] == P[k]:   # si el carácter hace matching
            if k == 0:
                return i   # hay un match completo y el patrón empieza en el índice i
            else:
                i -= 1     # retroceder: revisar el carácter previo en T y P
                k -= 1     
        else:
            j = last.get(T[i], -1)   # last[T[i]] es -1 si T[i] no es encontrado en el diccionario 
            i += m - min(k, j + 1)   # se calcula i para hacer salto de caracteres 
            k = m - 1                # volver a empezar en el final del patrón 

    return -1

def buscarPatronesOdioBoyer():
    patronesDeOdio = []
    with open("Patron.txt", "r", encoding="utf-8") as patrones:
        for patron in patrones:
            index = patron.find("\n")
            if patron[:index] != "":
                patronesDeOdio.append(patron[:index])
           
    with open("ComentariosConAutor.txt", "r", encoding="utf-8") as comentarios_file, \
         open("MensajesConOdio.txt", "w", encoding="utf-8") as salida:
        comentarios = comentarios_file.readlines()
        if not comentarios:
            messagebox.showinfo("Información", "El archivo de comentarios está vacío. Debes presionar extraer comentarios.")
            return
        for comentario in comentarios:
            for patron in patronesDeOdio:
                index = find_boyer_moore(comentario, patron)
                if index != -1:
                    print(f"Se encontró un mensaje de odio en el comentario: {comentario}")
                    messagebox.showinfo("Operación Exitosa", f"Se guardo los comentarios con odio en el archivo: MensajesConOdio.txt")
                    salida.write(comentario + "index: "+str(index))

#############################################################
#       KMP
#############################################################
def failure_fun(P):
    """
    Calcula la función de fallo (failure function) para el patrón P.
    Esta función es parte del algoritmo KMP para búsqueda eficiente de patrones.

    Parámetros:
    P (str): Patrón para el cual se calcula la función de fallo.

    Retorna:
    list: Lista con los valores de la función de fallo para cada posición del patrón.
    """
    m = len(P)
    valor_f = [0] * m  # Inicializa f(k) = 0 para todas las posiciones

    k = 0  # Longitud del prefijo más largo que también es sufijo
    j = 1  # Comienza desde la segunda posición del patrón

    while j < m:
        if P[j] == P[k]:
            valor_f[j] = k + 1
            j += 1
            k += 1
        elif k > 0:
            k = valor_f[k - 1]
        else:
            j += 1

    return valor_f

def find_kmp(T, P):
    """
    Implementa el algoritmo KMP para buscar el patrón P dentro del texto T.

    Parámetros:
    T (str): Texto donde se busca el patrón.
    P (str): Patrón que se desea encontrar.

    Retorna:
    int: Índice de la primera aparición del patrón en el texto, o -1 si no se encuentra.
    """
    n, m = len(T), len(P)

    if m == 0:
        return 0  # No hay patrón que buscar

    result_failure = failure_fun(P)  # Calcula la función de fallo para el patrón
    print('f(k) =', result_failure)
    j = 0  # Índice para el texto
    k = 0  # Índice para el patrón

    while j < n:
        if T[j] == P[k]:
            if k == m - 1:
                return j - m + 1  # Coincidencia completa encontrada
            j += 1
            k += 1
        elif k > 0:
            k = result_failure[k - 1]  # Retrocede en el patrón según la función de fallo
        else:
            j += 1

    return -1  # No se encontró el patrón

def buscarPatronesOdioKMP():
    patronesDeOdio = []
    with open("Patron.txt", "r", encoding="utf-8") as patrones:
        for patron in patrones:
            index = patron.find("\n")
            if patron[:index] != "":
                patronesDeOdio.append(patron[:index])   
    with open("ComentariosConAutor.txt", "r", encoding="utf-8") as comentarios_file, \
         open("MensajesConOdio.txt", "w", encoding="utf-8") as salida:
        comentarios = comentarios_file.readlines()
        if not comentarios:
            messagebox.showinfo("Información", "El archivo de comentarios está vacío. Debes presionar extraer comentarios.")
            return
        for comentario in comentarios:
            for patron in patronesDeOdio:
                index = find_kmp(comentario, patron)
                if index != -1:
                    print(f"Se encontró un mensaje de odio en el comentario: {comentario}")
                    messagebox.showinfo("Operación Exitosa", f"Se guardo los comentarios con odio en el archivo: MensajesConOdio.txt")
                    salida.write(comentario + "index: "+str(index))                  

#############################################################
#       Con una IA
#############################################################

print("Cargando modelo DistilBERT para detección de odio... (puede tardar la primera vez)")
try:
    # Este modelo es una versión afinada de DistilBERT para clasificación de toxicidad.
    # Es mucho más ligero y rápido que el BERT completo.
    clasificador_odio = pipeline(
        "text-classification",
        model="distilbert-base-uncased-finetuned-sst-2-english", # <-- MODELO LIGERO
        tokenizer="distilbert-base-uncased-finetuned-sst-2-english"
    )
except Exception as e:
    clasificador_odio = None

def buscarPatronesOdioIA():
    """
    Analiza los comentarios usando un modelo DistilBERT ligero.
    """
    if clasificador_odio is None:
        messagebox.showerror("Error de IA", "El modelo DistilBERT no pudo ser cargado.")
        return
    try:
        with open("ComentariosConAutor.txt", "r", encoding="utf-8") as comentarios_file, \
             open("MensajesConOdio.txt", "w", encoding="utf-8") as salida_file:
            
            comentarios = [line.strip() for line in comentarios_file.readlines() if line.strip()]
            if not comentarios:
                messagebox.showinfo("Información", "El archivo de comentarios está vacío. Debes presionar extraer comentarios.")
                return
            
            # El pipeline de transformers es muy eficiente y puede procesar la lista entera
            resultados_ia = clasificador_odio(comentarios)

            comentarios_con_odio = []

            for comentario, resultado in zip(comentarios, resultados_ia):
                etiqueta = resultado['label']
                score = resultado['score']

                # Consideramos "odio" si la etiqueta es NEGATIVE y la confianza es alta
                if etiqueta == 'NEGATIVE' and score > 0.85: # Umbral de confianza del 85%
                    comentarios_con_odio.append(comentario)
            
            if comentarios_con_odio:
                salida_file.write("\n".join(comentarios_con_odio))
                messagebox.showinfo(
                    "Operación Exitosa",
                    f"Se encontraron {len(comentarios_con_odio)} comentarios potencialmente negativos.\n"
                    "Se guardaron en 'MensajesConOdio.txt'."
                )
            else:
                messagebox.showinfo("Análisis Completo", "No se encontraron comentarios de odio/negativos.")

    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró el archivo 'ComentariosConAutor.txt'.")
    except Exception as e:
        messagebox.showerror("Error Inesperado", f"Ocurrió un error durante el análisis: {e}")

#############################################################
#       Accion boton extraer comentarios
#############################################################
generar.bind("<Button-1>", lambda event: extraccionComentarios())
#############################################################
#       Accion boton cambiar palabras de odio
#############################################################
changeWords.bind("<Button-1>", lambda event: abrir_ventana_palabras())
#############################################################
#       Accion boton realizar busqueda
#############################################################
busquedaPatron.bind("<Button-1>", lambda event: abrir_ventana_algoritmos())

ventana.mainloop()
    


