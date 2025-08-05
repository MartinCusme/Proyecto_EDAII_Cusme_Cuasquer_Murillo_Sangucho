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
    img_original_pil = Image.open("./Imagenes/Fondo.jpeg")
    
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
    img_logo_pil = Image.open("./Imagenes/pythonLogo.jpeg") 
    img_logo_pil = img_logo_pil.resize((150, 160)) 
    photo_logo = ImageTk.PhotoImage(img_logo_pil)
    logo_label = Label(ventana, image=photo_logo, bg=color_fondo) 
    logo_label.place(relx=0.011, rely=0.04) 
except FileNotFoundError:
    print("Error: No se encontró el archivo 'python_logo.png'")
try:
    img_logo_pil2 = Image.open("./Imagenes/EPN.png") 
    img_logo_pil2 = img_logo_pil2.resize((150, 160)) 
    photo_logo2 = ImageTk.PhotoImage(img_logo_pil2)
    logo_label2 = Label(ventana, image=photo_logo2, bg=color_fondo) 
    logo_label2.place(relx=0.817, rely=0.04) 
except FileNotFoundError:
    print("Error: No se encontró el archivo 'python_logo.png'")

text2 = Label(ventana,text="Proyecto EDA 2")
text2.place(relx=0.51, rely=0.17, anchor='center',width=600, height=169)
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
            async for comment in api.video(id=idt).comments(count=200):    
                try:
                    if comment.text != None and len(comment.text) < 200:
                        lista.append(comment.as_dict)
                except Exception as e:
                    if "None -> TikTok returned an empty response." in str(e):
                        messagebox.showerror("Error Scrapping", f"{e}")
                        return None
        else:
            async for video in api.trending.videos(count=30):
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
import json

def abrir_ventana_palabras():
    """
    Crea y configura una nueva ventana para gestionar patrones de odio desde JSON
    """
    ventana_palabras = Toplevel(ventana)
    ventana_palabras.title("Gestionar Patrones de Odio")
    ventana_palabras.geometry("900x790")
    ventana_palabras.minsize(850, 650)
    ventana_palabras.configure(bg="white")
    
    ventana_palabras.transient(ventana)
    ventana_palabras.grab_set()

    # Frame principal
    main_frame = Frame(ventana_palabras, bg="white")
    main_frame.pack(fill=BOTH, expand=True, padx=15, pady=15)
    
    # Título
    titulo = Label(main_frame, 
                   text="GESTIÓN DE PATRONES DE ODIO", 
                   font=("Britannic Bold", 16, "bold"),
                   bg="white", fg="#295571")
    titulo.pack(pady=(0, 20))
    
    # Frame para agregar nuevo patrón
    frame_agregar = LabelFrame(main_frame, text="Agregar Nuevo Patrón", 
                              font=("Arial", 12, "bold"), bg="white", fg="#295571")
    frame_agregar.pack(fill=X, pady=(0, 20))
    
    # Campos de entrada
    campos_frame = Frame(frame_agregar, bg="white")
    campos_frame.pack(fill=X, padx=15, pady=15)
    
    # Patrón/Frase
    Label(campos_frame, text="Patrón/Frase:", font=("Arial", 11, "bold"), 
          bg="white", fg="#333").grid(row=0, column=0, sticky=W, pady=5)
    entry_patron = Entry(campos_frame, font=("Arial", 11), width=50, 
                        relief="solid", bd=1)
    entry_patron.grid(row=0, column=1, padx=(10, 0), pady=5, sticky=W+E)
    
    # Categoría
    Label(campos_frame, text="Categoría:", font=("Arial", 11, "bold"), 
          bg="white", fg="#333").grid(row=1, column=0, sticky=W, pady=5)
    entry_categoria = Entry(campos_frame, font=("Arial", 11), width=50, 
                           relief="solid", bd=1)
    entry_categoria.grid(row=1, column=1, padx=(10, 0), pady=5, sticky=W+E)
    
    # Nivel de alerta
    Label(campos_frame, text="Nivel de Alerta (1-5):", font=("Arial", 11, "bold"), 
          bg="white", fg="#333").grid(row=2, column=0, sticky=W, pady=5)
    
    nivel_frame = Frame(campos_frame, bg="white")
    nivel_frame.grid(row=2, column=1, padx=(10, 0), pady=5, sticky=W)
    
    var_nivel = IntVar(value=3)
    for i in range(1, 6):
        rb = Radiobutton(nivel_frame, text=str(i), variable=var_nivel, value=i,
                        font=("Arial", 10), bg="white", fg="#333")
        rb.pack(side=LEFT, padx=5)
    
    # Contexto/Explicación
    Label(campos_frame, text="Contexto/Explicación:", font=("Arial", 11, "bold"), 
          bg="white", fg="#333").grid(row=3, column=0, sticky=NW, pady=5)
    
    text_contexto = Text(campos_frame, height=3, width=50, font=("Arial", 10), 
                        relief="solid", bd=1, wrap=WORD)
    text_contexto.grid(row=3, column=1, padx=(10, 0), pady=5, sticky=W+E)
    
    campos_frame.columnconfigure(1, weight=1)
    
    # Botón agregar
    btn_agregar = Button(frame_agregar, text="Agregar Patrón", 
                        font=("Britannic Bold", 11, "normal"),
                        bg="#28A745", fg="white", padx=20, pady=8,
                        command=lambda: agregar_patron(entry_patron, entry_categoria, 
                                                     var_nivel, text_contexto, lista_patrones))
    btn_agregar.pack(pady=(0, 15))
    
    # Frame para lista de patrones existentes
    frame_lista = LabelFrame(main_frame, text="Patrones Existentes", 
                            font=("Arial", 12, "bold"), bg="white", fg="#295571")
    frame_lista.pack(fill=X, pady=(0, 10))
    
    # Frame scrolleable para la lista
    canvas_frame = Frame(frame_lista, bg="white")
    canvas_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)
    
    canvas_lista = Canvas(canvas_frame, bg="white", highlightthickness=1, highlightcolor="#CCCCCC")
    scrollbar_lista = Scrollbar(canvas_frame, orient=VERTICAL, command=canvas_lista.yview)
    lista_patrones = Frame(canvas_lista, bg="white")
    
    lista_patrones.bind(
        "<Configure>",
        lambda e: canvas_lista.configure(scrollregion=canvas_lista.bbox("all"))
    )
    
    canvas_lista.create_window((0, 0), window=lista_patrones, anchor="nw")
    canvas_lista.configure(yscrollcommand=scrollbar_lista.set)
    
    # Botón recargar
    btn_recargar = Button(frame_lista, text="Recargar Lista", 
                         font=("Britannic Bold", 10, "normal"),
                         bg="#007BFF", fg="white", padx=15, pady=5,
                         command=lambda: cargar_patrones_json(lista_patrones))
    btn_recargar.pack(pady=(0, 10))
    
    # Configurar scrolling con mouse wheel
    def on_mousewheel_lista(event):
        canvas_lista.yview_scroll(int(-1*(event.delta/120)), "units")
    
    canvas_lista.bind("<MouseWheel>", on_mousewheel_lista)
    
    # Empaquetar canvas y scrollbar
    canvas_lista.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar_lista.pack(side=RIGHT, fill=Y)
    
    # Cargar patrones al inicio
    cargar_patrones_json(lista_patrones)

def cargar_patrones_json(lista_frame):
    """Carga los patrones desde el archivo JSON y los muestra en la lista"""
    # Limpiar lista actual
    for widget in lista_frame.winfo_children():
        widget.destroy()
    
    try:
        with open("patrones_odio.json", "r", encoding="utf-8") as archivo:
            patrones = json.load(archivo)
            
        if not patrones:
            Label(lista_frame, text="No hay patrones guardados", 
                  font=("Arial", 12), bg="white", fg="#666").pack(pady=20)
            return
            
        for i, patron in enumerate(patrones):
            # Frame contenedor para cada patrón
            patron_frame = Frame(lista_frame, bg="#F8F9FA", relief="solid", bd=1)
            patron_frame.pack(fill=X, padx=5, pady=5)
            
            # Información del patrón
            info_frame = Frame(patron_frame, bg="#F8F9FA")
            info_frame.pack(fill=X, padx=15, pady=10)
            
            # Primera línea: Patrón y nivel
            linea1 = Frame(info_frame, bg="#F8F9FA")
            linea1.pack(fill=X, pady=(0, 5))
            
            Label(linea1, text="Patrón: ", font=("Arial", 11, "bold"), 
                  bg="#F8F9FA", fg="#333").pack(side=LEFT)
            Label(linea1, text=patron.get("patron_frase", ""), font=("Arial", 11), 
                  bg="#F8F9FA", fg="#0066CC").pack(side=LEFT)
            
            Label(linea1, text=" | Nivel: ", font=("Arial", 11, "bold"), 
                  bg="#F8F9FA", fg="#333").pack(side=LEFT)
            
            nivel = patron.get("nivel_alerta", 1)
            color_nivel = "#FF4444" if nivel >= 4 else "#FFB84D" if nivel >= 2 else "#44FF44"
            Label(linea1, text=str(nivel), font=("Arial", 11, "bold"), 
                  bg="#F8F9FA", fg=color_nivel).pack(side=LEFT)
            
            # Segunda línea: Categoría
            linea2 = Frame(info_frame, bg="#F8F9FA")
            linea2.pack(fill=X, pady=(0, 5))
            
            Label(linea2, text="Categoría: ", font=("Arial", 10, "bold"), 
                  bg="#F8F9FA", fg="#666").pack(side=LEFT)
            Label(linea2, text=patron.get("categoria", ""), font=("Arial", 10), 
                  bg="#F8F9FA", fg="#666").pack(side=LEFT)
            
            # Tercera línea: Contexto
            if patron.get("contexto_explicacion"):
                linea3 = Frame(info_frame, bg="#F8F9FA")
                linea3.pack(fill=X, pady=(0, 10))
                
                Label(linea3, text="Contexto: ", font=("Arial", 10, "bold"), 
                      bg="#F8F9FA", fg="#666").pack(anchor=W)
                Label(linea3, text=patron.get("contexto_explicacion", ""), 
                      font=("Arial", 10), bg="#F8F9FA", fg="#666", 
                      wraplength=600, justify=LEFT).pack(anchor=W, fill=X)
            
            # Botón eliminar
            btn_eliminar = Button(info_frame, text="🗑️ Eliminar", 
                                 font=("Arial", 9, "normal"),
                                 bg="#DC3545", fg="white", padx=10, pady=3,
                                 command=lambda idx=i: eliminar_patron(idx, lista_frame))
            btn_eliminar.pack(anchor=E, pady=(5, 0))
            
    except FileNotFoundError:
        # Crear archivo vacío si no existe
        with open("patrones_odio.json", "w", encoding="utf-8") as archivo:
            json.dump([], archivo, ensure_ascii=False, indent=2)
        Label(lista_frame, text="Archivo creado. No hay patrones guardados", 
              font=("Arial", 12), bg="white", fg="#666").pack(pady=20)
    except json.JSONDecodeError:
        messagebox.showerror("Error", "El archivo JSON está corrupto")
    except Exception as e:
        messagebox.showerror("Error", f"Error al cargar patrones: {e}")

def agregar_patron(entry_patron, entry_categoria, var_nivel, text_contexto, lista_frame):
    """Agrega un nuevo patrón al archivo JSON"""
    patron_texto = entry_patron.get().strip()
    categoria = entry_categoria.get().strip()
    nivel = var_nivel.get()
    contexto = text_contexto.get("1.0", "end-1c").strip()
    
    if not patron_texto:
        messagebox.showerror("Error", "El patrón/frase es obligatorio")
        return
    
    if not categoria:
        messagebox.showerror("Error", "La categoría es obligatoria")
        return
    
    try:
        # Cargar patrones existentes
        try:
            with open("patrones_odio.json", "r", encoding="utf-8") as archivo:
                patrones = json.load(archivo)
        except FileNotFoundError:
            patrones = []
        
        # Verificar si el patrón ya existe
        for patron_existente in patrones:
            if patron_existente.get("patron_frase", "").lower() == patron_texto.lower():
                messagebox.showerror("Error", "Este patrón ya existe")
                return
        
        # Crear nuevo patrón
        nuevo_patron = {
            "patron_frase": patron_texto,
            "categoria": categoria,
            "nivel_alerta": nivel,
            "contexto_explicacion": contexto
        }
        
        # Agregar y guardar
        patrones.append(nuevo_patron)
        
        with open("patrones_odio.json", "w", encoding="utf-8") as archivo:
            json.dump(patrones, archivo, ensure_ascii=False, indent=2)
        
        # Limpiar campos
        entry_patron.delete(0, END)
        entry_categoria.delete(0, END)
        var_nivel.set(3)
        text_contexto.delete("1.0", END)
        
        # Recargar lista
        cargar_patrones_json(lista_frame)
        
        messagebox.showinfo("Éxito", "Patrón agregado correctamente")
        
    except Exception as e:
        messagebox.showerror("Error", f"Error al agregar patrón: {e}")

def eliminar_patron(indice, lista_frame):
    """Elimina un patrón del archivo JSON"""
    respuesta = messagebox.askyesno("Confirmar", 
                                   "¿Estás seguro de que quieres eliminar este patrón?")
    if not respuesta:
        return
    
    try:
        with open("patrones_odio.json", "r", encoding="utf-8") as archivo:
            patrones = json.load(archivo)
        
        if 0 <= indice < len(patrones):
            patron_eliminado = patrones.pop(indice)
            
            with open("patrones_odio.json", "w", encoding="utf-8") as archivo:
                json.dump(patrones, archivo, ensure_ascii=False, indent=2)
            
            # Recargar lista
            cargar_patrones_json(lista_frame)
            
            messagebox.showinfo("Éxito", 
                               f"Patrón '{patron_eliminado.get('patron_frase', '')}' eliminado")
        else:
            messagebox.showerror("Error", "Índice de patrón inválido")
            
    except Exception as e:
        messagebox.showerror("Error", f"Error al eliminar patrón: {e}")

#############################################################
#       NUEVAS CLASES Y FUNCIONES PARA RESULTADOS
#############################################################
class ResultadoOdio:
    def __init__(self, autor, mensaje, patron, nivel, descripcion=""):
        self.autor = autor
        self.mensaje = mensaje
        self.patron = patron
        self.nivel = nivel
        self.descripcion = descripcion

def crear_barra_nivel(parent, nivel):
    """Crea una barra de colores según el nivel de odio"""
    frame_barra = Frame(parent, width=100, height=20, bg="white")
    frame_barra.pack_propagate(False)
    
    # Definir colores según el nivel
    if nivel >= 4:
        color = "#FF4444"  # Rojo
        fill_width = 100
    elif nivel >= 2:
        color = "#FFB84D"  # Amarillo/Naranja
        fill_width = int((nivel / 4) * 100)
    else:
        color = "#44FF44"  # Verde
        fill_width = int((nivel / 4) * 100)
    
    # Canvas para la barra
    canvas = Canvas(frame_barra, width=100, height=20, highlightthickness=0, bg="white")
    canvas.pack()
    
    # Fondo gris
    canvas.create_rectangle(2, 2, 98, 18, fill="#CCCCCC", outline="#999999")
    # Barra de color
    canvas.create_rectangle(2, 2, fill_width-2, 18, fill=color, outline="")
    # Texto del nivel
    canvas.create_text(50, 10, text=str(nivel), fill="black", font=("Arial", 8, "bold"))
    
    return frame_barra

def mostrar_ventana_resultados(resultados, algoritmo_usado):
    """Muestra una ventana con los resultados de búsqueda de odio"""
    if not resultados:
        messagebox.showinfo("Sin Resultados", "No se encontraron mensajes de odio.")
        return
    
    # Crear ventana principal
    ventana_resultados = Toplevel(ventana)
    ventana_resultados.title(f"Resultados - {algoritmo_usado} ({len(resultados)} mensajes)")
    ventana_resultados.geometry("1000x700")
    ventana_resultados.minsize(900, 600)
    ventana_resultados.configure(bg="white")
    
    # Frame principal
    main_frame = Frame(ventana_resultados, bg="white")
    main_frame.pack(fill=BOTH, expand=True, padx=15, pady=15)
    
    # Título
    titulo_frame = Frame(main_frame, bg="white")
    titulo_frame.pack(fill=X, pady=(0, 20))
    
    titulo = Label(titulo_frame, 
                   text=f"MENSAJES DE ODIO DETECTADOS - {algoritmo_usado}", 
                   font=("Britannic Bold", 16, "bold"),
                   bg="white", fg="#295571")
    titulo.pack()
    
    # Frame para botones de exportación
    botones_frame = Frame(titulo_frame, bg="white")
    botones_frame.pack(pady=(10, 0))
    
    btn_excel = Button(botones_frame, 
                       text="Exportar a Excel", 
                       font=("Britannic Bold", 11, "normal"),
                       bg="#2E8B57", fg="white",
                       padx=20, pady=5,
                       command=lambda: exportar_excel(resultados))
    btn_excel.pack(side=LEFT, padx=(0, 10))
    
    btn_txt = Button(botones_frame, 
                     text="Exportar a TXT", 
                     font=("Britannic Bold", 11, "normal"),
                     bg="#4682B4", fg="white",
                     padx=20, pady=5,
                     command=lambda: exportar_txt(resultados))
    btn_txt.pack(side=LEFT)
    
    # Frame scrolleable
    canvas_frame = Frame(main_frame, bg="white")
    canvas_frame.pack(fill=BOTH, expand=True)
    
    # Canvas y scrollbar
    canvas = Canvas(canvas_frame, bg="white", highlightthickness=1, highlightcolor="#CCCCCC")
    scrollbar = Scrollbar(canvas_frame, orient=VERTICAL, command=canvas.yview)
    scrollable_frame = Frame(canvas, bg="white")
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    # Mostrar cada resultado
    for i, resultado in enumerate(resultados, 1):
        # Frame contenedor para cada mensaje
        mensaje_frame = Frame(scrollable_frame, bg="#F8F9FA", relief="solid", bd=1)
        mensaje_frame.pack(fill=X, padx=5, pady=8)
        
        # Frame superior con información principal
        info_frame = Frame(mensaje_frame, bg="#F8F9FA")
        info_frame.pack(fill=X, padx=15, pady=10)
        
        # Primera línea: Autor y Patrón
        linea1_frame = Frame(info_frame, bg="#F8F9FA")
        linea1_frame.pack(fill=X, pady=(0, 5))
        
        Label(linea1_frame, text=f"Autor: ", 
              font=("Arial", 11, "bold"), bg="#F8F9FA", fg="#333333").pack(side=LEFT)
        Label(linea1_frame, text=resultado.autor, 
              font=("Arial", 11, "normal"), bg="#F8F9FA", fg="#0066CC").pack(side=LEFT)
        
        Label(linea1_frame, text=" | Patrón: ", 
              font=("Arial", 11, "bold"), bg="#F8F9FA", fg="#333333").pack(side=LEFT)
        Label(linea1_frame, text=resultado.patron, 
              font=("Arial", 11, "normal"), bg="#F8F9FA", fg="#CC0000").pack(side=LEFT)
        
        # Segunda línea: Nivel con barra
        linea2_frame = Frame(info_frame, bg="#F8F9FA")
        linea2_frame.pack(fill=X, pady=(0, 10))
        
        Label(linea2_frame, text="Nivel: ", 
              font=("Arial", 11, "bold"), bg="#F8F9FA", fg="#333333").pack(side=LEFT)
        Label(linea2_frame, text=str(resultado.nivel), 
              font=("Arial", 11, "bold"), bg="#F8F9FA", fg="#333333").pack(side=LEFT, padx=(0, 10))
        
        # Barra de nivel
        barra = crear_barra_nivel(linea2_frame, resultado.nivel)
        barra.pack(side=LEFT)
        
        # Mensaje
        mensaje_text_frame = Frame(info_frame, bg="#F8F9FA")
        mensaje_text_frame.pack(fill=X, pady=(0, 10))
        
        Label(mensaje_text_frame, text="Mensaje: ", 
              font=("Arial", 11, "bold"), bg="#F8F9FA", fg="#333333").pack(anchor=W)
        
        # Text widget para el mensaje (permite selección y copia)
        mensaje_text = Text(mensaje_text_frame, height=2, wrap=WORD, 
                           font=("Arial", 10), bg="white", fg="#333333",
                           relief="solid", bd=1, padx=8, pady=5)
        mensaje_text.pack(fill=X, pady=(5, 0))
        mensaje_text.insert("1.0", resultado.mensaje)
        mensaje_text.config(state=DISABLED)  # Solo lectura
        
        # Descripción (si existe)
        if resultado.descripcion:
            desc_frame = Frame(info_frame, bg="#F8F9FA")
            desc_frame.pack(fill=X, pady=(5, 0))
            
            Label(desc_frame, text="Descripción: ", 
                  font=("Arial", 10, "bold"), bg="#F8F9FA", fg="#666666").pack(anchor=W)
            Label(desc_frame, text=resultado.descripcion, 
                  font=("Arial", 10), bg="#F8F9FA", fg="#666666", 
                  wraplength=800, justify=LEFT).pack(anchor=W, fill=X)
    
    # Configurar scrolling con mouse wheel
    def on_mousewheel(event):
        canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    canvas.bind("<MouseWheel>", on_mousewheel)
    
    # Empaquetar canvas y scrollbar
    canvas.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

def exportar_excel(resultados):
    """Exporta los resultados a un archivo CSV con el formato especificado"""
    try:
        import csv
        
        # Nombre del archivo
        nombre_archivo = "resultados_odio.csv"
        
        with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo_csv:
            writer = csv.writer(archivo_csv)
            
            # Escribir encabezados
            writer.writerow(['ID', 'Mensaje de Entrada', 'Patrón Buscado', '¿Detectado? (Sí/No)', 
                           'Posición(es)', 'Algoritmo Usado', 'Comentario o Error'])
            
            # Escribir cada resultado
            for i, resultado in enumerate(resultados, 1):
                # Determinar la posición basada en el algoritmo usado
                if "posición" in resultado.descripcion.lower():
                    # Extraer posición de la descripción
                    import re
                    match = re.search(r'posición (\d+)', resultado.descripcion)
                    posicion = match.group(1) if match else "0"
                else:
                    posicion = "0"  # Para IA u otros casos
                
                # Determinar algoritmo desde el patrón o descripción
                if "IA-" in resultado.patron:
                    algoritmo = "IA (DistilBERT)"
                elif "Boyer" in resultado.descripcion:
                    algoritmo = "Boyer-Moore"
                elif "KMP" in resultado.descripcion:
                    algoritmo = "KMP"
                else:
                    algoritmo = "Desconocido"
                
                writer.writerow([
                    i,  # ID
                    resultado.mensaje,  # Mensaje de Entrada
                    resultado.patron,   # Patrón Buscado
                    "Sí",              # ¿Detectado?
                    posicion,          # Posición(es)
                    algoritmo,         # Algoritmo Usado
                    resultado.descripcion  # Comentario o Error
                ])
        
        messagebox.showinfo("Exportar CSV", f"Archivo CSV creado exitosamente: {nombre_archivo}")
        
    except Exception as e:
        messagebox.showerror("Error", f"Error al exportar CSV: {e}")

def exportar_txt(resultados):
    """Exporta los resultados a un archivo TXT con formato campo:valor"""
    try:
        # Nombre del archivo
        nombre_archivo = "resultados_odio.txt"
        
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo_txt:
            archivo_txt.write("=== RESULTADOS DE DETECCIÓN DE ODIO ===\n\n")
            
            for i, resultado in enumerate(resultados, 1):
                # Determinar la posición basada en el algoritmo usado
                if "posición" in resultado.descripcion.lower():
                    import re
                    match = re.search(r'posición (\d+)', resultado.descripcion)
                    posicion = match.group(1) if match else "0"
                else:
                    posicion = "0"
                
                # Determinar algoritmo
                if "IA-" in resultado.patron:
                    algoritmo = "IA (DistilBERT)"
                elif "Boyer" in resultado.descripcion:
                    algoritmo = "Boyer-Moore"
                elif "KMP" in resultado.descripcion:
                    algoritmo = "KMP"
                else:
                    algoritmo = "Desconocido"
                
                archivo_txt.write(f"ID: {i}\n")
                archivo_txt.write(f"Mensaje de Entrada: {resultado.mensaje}\n")
                archivo_txt.write(f"Patrón Buscado: {resultado.patron}\n")
                archivo_txt.write(f"¿Detectado? (Sí/No): Sí\n")
                archivo_txt.write(f"Posición(es): {posicion}\n")
                archivo_txt.write(f"Algoritmo Usado: {algoritmo}\n")
                archivo_txt.write(f"Comentario o Error: {resultado.descripcion}\n")
                archivo_txt.write("-" * 50 + "\n\n")
        
        messagebox.showinfo("Exportar TXT", f"Archivo TXT creado exitosamente: {nombre_archivo}")
        
    except Exception as e:
        messagebox.showerror("Error", f"Error al exportar TXT: {e}")

#############################################################
#       Booyer Moore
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
    """Búsqueda Boyer Moore modificada para mostrar resultados en ventana"""
    try:
        # Cargar patrones desde JSON
        with open("patrones_odio.json", "r", encoding="utf-8") as archivo_json:
            patrones_data = json.load(archivo_json)
            
        if not patrones_data:
            messagebox.showinfo("Información", "No hay patrones de odio configurados. Agrega algunos patrones primero.")
            return
        
        with open("ComentariosConAutor.txt", "r", encoding="utf-8") as comentarios_file:
            comentarios = [line.strip() for line in comentarios_file.readlines() if line.strip()]
            if not comentarios:
                messagebox.showinfo("Información", "El archivo de comentarios está vacío. Debes presionar extraer comentarios.")
                return
            
            resultados = []
            
            # Analizar cada comentario
            for comentario in comentarios:
                try:
                    # Extraer autor y mensaje
                    autor_msg = comentario.split(": ", 1)
                    autor = autor_msg[0] if len(autor_msg) > 1 else "Desconocido"
                    mensaje = autor_msg[1] if len(autor_msg) > 1 else comentario
                    
                    # Buscar cada patrón en el mensaje
                    for patron_data in patrones_data:
                        patron_frase = patron_data.get("patron_frase", "")
                        categoria = patron_data.get("categoria", "Sin categoría")
                        nivel_alerta = patron_data.get("nivel_alerta", 1)
                        contexto = patron_data.get("contexto_explicacion", "")
                        
                        # Buscar patrón usando Boyer-Moore
                        index = find_boyer_moore(mensaje.lower(), patron_frase.lower())
                        if index != -1:
                            descripcion = f"Patrón '{patron_frase}' encontrado en posición {index} usando algoritmo Boyer-Moore. Categoría: {categoria}"
                            if contexto:
                                descripcion += f". {contexto}"
                            
                            resultado = ResultadoOdio(autor, mensaje, patron_frase, nivel_alerta, descripcion)
                            resultados.append(resultado)
                            
                except Exception as e:
                    print(f"Error procesando comentario: {e}")
                    continue
            
            mostrar_ventana_resultados(resultados, "Boyer Moore")
            
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró el archivo 'patrones_odio.json' o 'ComentariosConAutor.txt'.")
    except json.JSONDecodeError:
        messagebox.showerror("Error", "El archivo 'patrones_odio.json' tiene un formato JSON inválido.")
    except Exception as e:
        messagebox.showerror("Error Inesperado", f"Ocurrió un error durante el análisis: {e}")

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
    """Búsqueda KMP modificada para mostrar resultados en ventana"""
    try:
        # Cargar patrones desde JSON
        with open("patrones_odio.json", "r", encoding="utf-8") as archivo_json:
            patrones_data = json.load(archivo_json)
            
        if not patrones_data:
            messagebox.showinfo("Información", "No hay patrones de odio configurados. Agrega algunos patrones primero.")
            return
        
        with open("ComentariosConAutor.txt", "r", encoding="utf-8") as comentarios_file:
            comentarios = [line.strip() for line in comentarios_file.readlines() if line.strip()]
            if not comentarios:
                messagebox.showinfo("Información", "El archivo de comentarios está vacío. Debes presionar extraer comentarios.")
                return
            
            resultados = []
            
            # Analizar cada comentario
            for comentario in comentarios:
                try:
                    # Extraer autor y mensaje
                    autor_msg = comentario.split(": ", 1)
                    autor = autor_msg[0] if len(autor_msg) > 1 else "Desconocido"
                    mensaje = autor_msg[1] if len(autor_msg) > 1 else comentario
                    
                    # Buscar cada patrón en el mensaje
                    for patron_data in patrones_data:
                        patron_frase = patron_data.get("patron_frase", "")
                        categoria = patron_data.get("categoria", "Sin categoría")
                        nivel_alerta = patron_data.get("nivel_alerta", 1)
                        contexto = patron_data.get("contexto_explicacion", "")
                        
                        # Buscar patrón usando KMP
                        index = find_kmp(mensaje.lower(), patron_frase.lower())
                        if index != -1:
                            descripcion = f"Patrón '{patron_frase}' encontrado en posición {index} usando algoritmo KMP. Categoría: {categoria}"
                            if contexto:
                                descripcion += f". {contexto}"
                            
                            resultado = ResultadoOdio(autor, mensaje, patron_frase, nivel_alerta, descripcion)
                            resultados.append(resultado)
                            
                except Exception as e:
                    print(f"Error procesando comentario: {e}")
                    continue
            
            mostrar_ventana_resultados(resultados, "KMP")
            
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró el archivo 'patrones_odio.json' o 'ComentariosConAutor.txt'.")
    except json.JSONDecodeError:
        messagebox.showerror("Error", "El archivo 'patrones_odio.json' tiene un formato JSON inválido.")
    except Exception as e:
        messagebox.showerror("Error Inesperado", f"Ocurrió un error durante el análisis: {e}")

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
    """Búsqueda con IA modificada para mostrar resultados en ventana"""
    if clasificador_odio is None:
        messagebox.showerror("Error de IA", "El modelo DistilBERT no pudo ser cargado.")
        return
    
    try:
        with open("ComentariosConAutor.txt", "r", encoding="utf-8") as comentarios_file:
            comentarios = [line.strip() for line in comentarios_file.readlines() if line.strip()]
            if not comentarios:
                messagebox.showinfo("Información", "El archivo de comentarios está vacío. Debes presionar extraer comentarios.")
                return
            
            resultados = []
            
            # Analizar cada comentario
            for comentario in comentarios:
                try:
                    # Extraer solo el texto del mensaje para análisis
                    autor_msg = comentario.split(": ", 1)
                    autor = autor_msg[0] if len(autor_msg) > 1 else "Desconocido"
                    mensaje = autor_msg[1] if len(autor_msg) > 1 else comentario
                    
                    # Analizar con IA
                    resultado_ia = clasificador_odio(mensaje)
                    etiqueta = resultado_ia[0]['label']
                    score = resultado_ia[0]['score']
                    
                    # Consideramos "odio" si es NEGATIVE con alta confianza
                    if etiqueta == 'NEGATIVE' and score > 0.75:
                        # Calcular nivel basado en el score
                        if score > 0.95:
                            nivel = 5
                        elif score > 0.90:
                            nivel = 4
                        elif score > 0.85:
                            nivel = 3
                        elif score > 0.80:
                            nivel = 2
                        else:
                            nivel = 1
                        
                        descripcion = f"Contenido negativo detectado por IA con confianza de {score:.2%}"
                        patron = f"IA-Negativo ({score:.1%})"
                        
                        resultado = ResultadoOdio(autor, mensaje, patron, nivel, descripcion)
                        resultados.append(resultado)
                        
                except Exception as e:
                    print(f"Error procesando comentario: {e}")
                    continue
            
            mostrar_ventana_resultados(resultados, "IA (DistilBERT)")
            
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró el archivo 'ComentariosConAutor.txt'.")
    except Exception as e:
        messagebox.showerror("Error Inesperado", f"Ocurrió un error durante el análisis: {e}")

def abrir_ventana_algoritmos():
    """Crea ventana para elegir algoritmo y ejecutarlo directamente"""
    try:
        # Verificar que existe el archivo de comentarios
        with open("ComentariosConAutor.txt", "r", encoding="utf-8") as f:
            comentarios = f.readlines()
            if not comentarios:
                messagebox.showinfo("Información", "El archivo de comentarios está vacío. Debes presionar 'Extraer Comentarios' primero.")
                return
                
        ventana_algoritmos = Toplevel(ventana)
        ventana_algoritmos.title("Elegir Algoritmo de Búsqueda")
        ventana_algoritmos.geometry("400x80")
        ventana_algoritmos.resizable(False, False)
        
        ventana_algoritmos.transient(ventana)
        ventana_algoritmos.grab_set()

        frame_botones = Frame(ventana_algoritmos)
        frame_botones.pack(pady=15, padx=15, fill='x') 
    
        btn_boyer = Button(
            frame_botones,
            text="Boyer Moore",
            font=("Britannic Bold", 11, "normal"),
            bg=color_original_bg,
            fg="white",
            padx=15, pady=8,
            command=lambda: [ventana_algoritmos.destroy(), buscarPatronesOdioBoyer()]
        )
        btn_boyer.pack(side=LEFT, padx=5) 

        btn_kmp = Button(
            frame_botones,
            text="KMP",
            font=("Britannic Bold", 11, "normal"),
            bg=color_original_bg,
            fg="white",
            padx=15, pady=8,
            command=lambda: [ventana_algoritmos.destroy(), buscarPatronesOdioKMP()]
        )
        btn_kmp.pack(side=LEFT, padx=5) 

        btn_ia = Button(
            frame_botones,
            text="IA (DistilBERT)",
            font=("Britannic Bold", 11, "normal"),
            bg=color_original_bg,
            fg="white",
            padx=15, pady=8,
            command=lambda: [ventana_algoritmos.destroy(), buscarPatronesOdioIA()]
        )
        btn_ia.pack(side=LEFT, padx=5) 
        
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró 'ComentariosConAutor.txt'. Debes presionar 'Extraer Comentarios' primero.")
    except Exception as e:
        messagebox.showerror("Error", f"Error inesperado: {e}")

#############################################################
#       Acciones de botones
#############################################################
generar.bind("<Button-1>", lambda event: extraccionComentarios())
changeWords.bind("<Button-1>", lambda event: abrir_ventana_palabras())
busquedaPatron.bind("<Button-1>", lambda event: abrir_ventana_algoritmos())

ventana.mainloop()