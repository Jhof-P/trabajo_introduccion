import tkinter as tk
from tkinter import ttk, messagebox     # ttk trae el Combobox; messagebox, los avisos

# Se define el titulo de la interfaz y los datos de el combobox
TITULO_VENTANA = "Calculadora Sencilla"
OPCIONES = ["+", "-", "x", "/"]   

# Se crea la funcion vinculada al boton de la calculadora
def calcular():
    error = False # Esta variable se usa como controlador del proceso
    try:
        n1 = float(numero1.get()) # Intentará crear una variable tomando el valor del primer entry y volviendolo  un float

    except ValueError: # En caso de que devuelva un ValueError 
        try:
            n2 = float(numero2.get()) # Intentará crear una variable tomando el valor del segundo entry y volviendolo un float
            error = True # Se le da un valor de Verdadero ya que un valor falló
            aviso1.config(text="Invalido")                                             # si el segundo valor si se guarda bien 
                                                                                       # muestra un mensaje dando el aviso de 
                                                                                       # "El primer valor no es valido"
        except ValueError: # En caso de que el segundo valor tambien devuelva un ValueError
            aviso1.config(text="Invalido")
            aviso2.config(text="Invalido")                                         # muestra un mensaje dando el aviso de 
                                                                                   # "Ningun valor es valido"
            error = True # Se le da un valor de Verdadero ya que ambos valores fallaron

    if error: # Esta condicional es la encargada de cortar el ciclo en caso de que el primer o ambos valores sean invalidos
        return
    
    try:
        n2 = int(numero2.get()) # Se comprueba nuevammente con el segundo valor en caso de que el primer valor si sea valido

    except ValueError: # En caso de que devuelva un ValueError
        aviso2.config(text="Invalido")                                              # muestra un mensaje dando el aviso de 
                                                                                    # "El segundo valor no es un numero"
        error = True # Se le da un valor de Verdadero ya que el segundo valor falló

    if error: # Esta condicional es la encargada de cortar el ciclo en caso de que el segundo valor sea invalido
            return

    if operador.get() == "": # Comprueba que se haya seleccionado un operador
        messagebox.showwarning("Dato invalido", "No selecciono ningun operador") # en caso de que no muestra un mensaje diciendo 
                                                                                 # "No selecciono ningun operador"
        error = True # Se le da un valor de Verdadero ya que el operador esta vacio

    if error: # Esta condicional es la encargada de cortar el ciclo en caso de que el operador sea invalido
        return

    # En caso de que la funcion no se corte por valores invalidos y si haya creado las variables, seguimos con el proceso

    # Borramos lo que contenga los entry
    aviso1.config(text="")
    aviso2.config(text="")
    numero1.delete(0, tk.END) 
    numero2.delete(0, tk.END)

    # Realizamos la operacion
    match operador.get(): # Tomará el texto que haya en el combobox
        # mira cual de los cuatro es y modifica el Label "resultado" para que muestre la operación y el resultado
        # y automaticamente pone el resultado en el primer Entry en caso de que quiera continuar trabajando ese valor
        case "+":
            resultado.config(text=f"{n1} + {n2} = {n1 + n2}")
            numero1.insert(0, f"{n1 + n2}")
        case "-":
            resultado.config(text=f"{n1} - {n2} = {n1 - n2}")
            numero1.insert(0, f"{n1 - n2}")
        case "x":
            resultado.config(text=f"{n1} x {n2} = {n1 * n2}")
            numero1.insert(0, f"{n1 * n2}")
        case "/":
            resultado.config(text=f"{n1} / {n2} = {n1 / n2}")
            numero1.insert(0, f"{n1 / n2}")

# Se crea la funcion vinculada al boton de limpiar
def limpiar():
    numero1.delete(0, tk.END) # Limpia el primer Entry
    numero2.delete(0, tk.END) # Limpia el segun Entry
    operador.delete(0, tk.END) # Limpia el combobox
    aviso1.config(text="")
    aviso2.config(text="") # deja la etiqueta de resultado sin texto


# Creamos la ventana con su configuracion
ventana = tk.Tk() 
ventana.title(TITULO_VENTANA) # Titulo
ventana.geometry("500x250") # Tamaño
ventana.config(bg="#696969") # Color

# Con este ciclo definimos el ancho de las columnas que vamos a usar 
for i in range(7): 
    ventana.columnconfigure(i, weight=1)

# Creamos un Label que se usara como titulo interno de la app
titulo = tk.Label(ventana,                           # ventana donde se mostrará
                  bg="#696969",                    # Color de fondo
                  fg="black",                        # Color de texto
                  text="Calculadora Sencilla",       # Texto
                  font=("Arial", 14)                 # Configuracion del texto
                  )

# Lo ubicamos dentro de la ventana donde se muestra
titulo.grid(row=1,                   # fila donde se ubica
            column=1,                # columna donde se ubica
            columnspan=5,            # columnas que ocupara
            rowspan=2,               # filas que ocupara
            sticky="ew",             # se alarga el label a la derecha e izquierda
            pady=(20,8)              # separacion en Y (arriba, abajo)
            )

# Creamos un Entry que se usara para tomar el primer valor
numero1 = tk.Entry(ventana,               # ventana donde se mostrará
                   bg="#91B49C",        # Color de fondo
                   width=10               # Largo
                   )

# Lo ubicamos dentro de la ventana donde se muestra
numero1.grid(row=4,                 # fila donde se ubica
             column=1,              # columna donde se ubica
             columnspan=2,          # columnas que ocupara
             sticky="ew",           # se alarga a la derecha e izquierda
             pady=10                # separacion en Y
             )

#
aviso1 = tk.Label(ventana,
                  bg="#696969",
                  text=""
                  )

aviso1.grid(row=5,
            column=1,
            columnspan=2,
            pady=8
            )

#
aviso2 = tk.Label(ventana,
                  bg="#696969",
                  text=""
                  )

aviso2.grid(row=5,
            column=4,
            columnspan=2,
            pady=8
            )

# Creamos un Entry que se usara para tomar el segundo valor
numero2 = tk.Entry(ventana,             # ventana donde se mostrará
                   bg="#91B49C",      # Color de fondo
                   width=10             # Largo
                   )

# Lo ubicamos dentro de la ventana donde se muestra
numero2.grid(row=4,              # fila donde se ubica
             column=4,           # columna donde se ubica
             columnspan=2,       # columnas que ocupara
             sticky="ew",        # se alarga a la derecha e izquierda
             pady=10             # separacion en Y
             )

# Creamos un combobox que se usara para que el usuario seleccione que tipo de operacion va a realizar
operador = ttk.Combobox(ventana,                # ventana donde se mostrará
                        values=OPCIONES,        # le damos las opciones que dara a elegir
                        width=2,                # largo
                        font=("Arial", 12)      # Configuracion del texto
                        )

# Lo ubicamos dentro de la ventana donde se muestra
operador.grid(row=4,            # fila donde se ubica
              column=3,         # columna donde se ubica
              pady=10)          # separacion en Y

# Creamos un Boton para que el usuario inicie el proceso y muestre el resultado
boton_calcular = tk.Button(ventana,                  # ventana donde se mostrará
                  text="Calcular",          # Texto que muestra el boton
                  bg="#808080",           # Color de fondo
                  fg="black",               # Color de texto
                  font=("Arial", 12),       # Configuracion del texto
                  command=calcular          # funcion que llama 
                  )

# Lo ubicamos dentro de la ventana donde se muestra
boton_calcular.grid(row=6,               # fila donde se ubica
                    column=2,            # columna donde se ubica
                    rowspan=2,           # filas que ocupara
                    columnspan=3,        # columnas que ocupara
                    sticky="ewsn"        # se alarga en todas las direcciones
                    )

# Creamos un Label que muestre el resultado
resultado = tk.Label(ventana,                 # ventana donde se mostrará
                     bg="#696969",          # Color de fondo
                     fg="black",              # Color de texto
                     text="",                 # Texto que muestra (se deja vacio ya que solo muestra los resultados)
                     font=("Arial", 16),      # Configuracion del texto
                     pady=10                  # separacion en Y
                     )

# Lo ubicamos dentro de la ventana donde se muestra
resultado.grid(row=9,                   # fila donde se ubica
               column=2,                # columna donde se ubica
               columnspan=3,            # columnas que ocupara
               rowspan=2,               # filas que ocupara
               sticky="ewsn"            # se alarga en todas las direcciones
               )

# Creamos un Boton para que el usuario limpie todos los espacios y el resultado en caso de que lo necesite
boton_limpiar = tk.Button(ventana,                  # ventana donde se mostrará
                          text="Limpiar",          # Texto que muestra el boton
                          bg="red",           # Color de fondo
                          fg="black",               # Color de texto
                          font=("Arial", 14),       # Configuracion del texto
                          command=limpiar          # funcion que llama 
                          )

# Lo ubicamos dentro de la ventana donde se muestra
boton_limpiar.grid(row=12,              # fila donde se ubica
                   column=3,            # columna donde se ubica
                   sticky="ewsn"        # se alarga en todas las direcciones
                   )

ventana.mainloop() # Mantiene la ventana abierta y tomando valores