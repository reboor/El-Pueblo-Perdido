# -*- coding: utf-8 -*-

############################
# PERSONAJES
############################

define p = Character("Pol")
define a = Character("Andy")
define m = Character("Martí")
define e = Character("Enric")

############################
# FONDOS
############################

image bg salon = im.Scale("living_room.jpg",1920,1080)
image bg cocina = im.Scale("kitchen.jpg",1920,1080)
image bg attic = im.Scale("attic.jpg",1920,1080)
image bg basement = im.Scale("basement.jpg",1920,1080)
image bg basement_lower = im.Scale("basement_lower.jpg",1920,1080)
image bg garden = im.Scale("garden.jpg",1920,1080)
image bg black = Solid("#000")

############################
# PERSONAJES IMÁGENES
############################

image pol = im.Scale("pol.png",300,500)
image andy = im.Scale("andy.png",300,500)
image marti = im.Scale("marti.png",300,500)
image enric = im.Scale("enric.png",300,500)

############################
# POSICIONES PERSONAJES
############################

transform left_pos:
    xalign 0.15
    yalign 1.0
    anchor (0.5,1.0)

transform mid_left:
    xalign 0.38
    yalign 1.0
    anchor (0.5,1.0)

transform mid_right:
    xalign 0.62
    yalign 1.0
    anchor (0.5,1.0)

transform right_pos:
    xalign 0.85
    yalign 1.0
    anchor (0.5,1.0)

############################
# VARIABLES
############################

default dia = 1
default acciones_dia = 0
default max_acciones = 10

default inventario = []

default generador = False
default tunel = False
default excavaciones = 0

############################
# ICONOS INVENTARIO
############################

image icon_nota = im.Scale("icon_nota.png",80,80)
image icon_foto = im.Scale("icon_foto.png",80,80)
image icon_diario = im.Scale("icon_diario.png",80,80)
image icon_libro = im.Scale("icon_libro.png",80,80)
image icon_llave = im.Scale("icon_llave.png",80,80)
image icon_pala = im.Scale("icon_pala.png",80,80)
image icon_destornillador = im.Scale("icon_destornillador.png",80,80)

############################
# INVENTARIO
############################
screen inventario():
    frame:
        xalign 0.98
        yalign 0.02
        padding (10,10)

        grid 2 5:
            spacing 10

            if "Nota incendio" in inventario:
                imagebutton:
                    idle "icon_nota"
                    action Call("objeto_nota")  # Cambiado Jump → Call

            if "Foto quemada" in inventario:
                imagebutton:
                    idle "icon_foto"
                    action Call("objeto_foto")  # Cambiado Jump → Call

            if "Diario" in inventario:
                imagebutton:
                    idle "icon_diario"
                    action Call("objeto_diario")  # Cambiado Jump → Call

            if "Libro viejo" in inventario:
                imagebutton:
                    idle "icon_libro"
                    action Call("objeto_libro")  # Cambiado Jump → Call

            if "Llave pequeña" in inventario:
                add "icon_llave"

            if "Pala" in inventario:
                add "icon_pala"

            if "Destornillador" in inventario:
                add "icon_destornillador"
            
############################
# VISOR DOCUMENTOS
############################

screen ver_documento(img):
    modal True
    add img xalign 0.5 yalign 0.5

    textbutton "Cerrar":
        xalign 0.5
        yalign 0.9
        action Return()

############################
# OBJETOS INVENTARIO CORREGIDOS
############################

# Nota del incendio
label objeto_nota:
    call screen ver_documento(img="nota_documento.png")
    return

# Foto quemada
label objeto_foto:
    call screen ver_documento(img="foto_documento.png")
    return

# Diario página 1
label objeto_diario:
    call screen ver_documento(img="diario1.png")

    menu:
        "Siguiente página":
            call objeto_diario2 from _call_objeto_diario2
        "Cerrar":
            return

# Diario página 2
label objeto_diario2:
    call screen ver_documento(img="diario2.png")

    menu:
        "Anterior página":
            call objeto_diario from _call_objeto_diario
        "Cerrar":
            call screen mapa

# Libro viejo
label objeto_libro:
    call screen ver_documento(img="libro_viejo.png")
    return

############################
# PERSONAJES EN ESCENA
############################

label personajes:
    show pol at left_pos
    show andy at mid_left
    show marti at mid_right
    show enric at right_pos
    return

############################
# AVANCE DE ACCIONES
############################

label avanzar_accion:
    $ acciones_dia += 1

    if acciones_dia >= max_acciones:
        jump fin_dia

    return

label fin_dia:
    scene bg black
    with fade

    "El día termina..."

    $ dia += 1
    $ acciones_dia = 0

    if dia >= 5:
        jump escena_final

    "Día [dia]"

    call screen mapa
    return

############################
# MAPA DE LA CASA
############################

screen mapa():
    add im.Scale("mapa_casa.png",1920,1080)

    text "Día [dia]" xpos 20 ypos 20

    # Salón
    imagebutton:
        xpos 210
        ypos 230
        xsize 420
        ysize 240
        idle Solid("#00000000")
        hover Solid("#ffffff35")
        action Jump("salon")

    # Ático
    imagebutton:
        xpos 630
        ypos 230
        xsize 320
        ysize 240
        idle Solid("#00000000")
        hover Solid("#ffffff35")
        action Jump("atico")

    # Cocina
    imagebutton:
        xpos 120
        ypos 470
        xsize 430
        ysize 260
        idle Solid("#00000000")
        hover Solid("#ffffff35")
        action Jump("cocina")

    # Sótano
    imagebutton:
        xpos 820
        ypos 470
        xsize 360
        ysize 260
        idle Solid("#00000000")
        hover Solid("#ffffff35")
        action Jump("sotano")

    # Sótano inferior
    imagebutton:
        xpos 450
        ypos 720
        xsize 350
        ysize 220
        idle Solid("#00000000")
        hover Solid("#ffffff35")
        action Jump("sotano_inferior")

    # Jardín
    imagebutton:
        xpos 1300
        ypos 180
        xsize 600
        ysize 760
        idle Solid("#00000000")
        hover Solid("#00ff0030")
        action Jump("jardin")
############################
# VISOR DOCUMENTOS
############################

screen ver_documento(img):
    modal True
    add img xalign 0.5 yalign 0.5

    textbutton "Cerrar":
        xalign 0.5
        yalign 0.9
        action Return()
############################
# START DEL JUEGO
############################

label start:
    scene bg salon
    with fade

    show screen inventario
    call personajes from _call_personajes

    p "¿Dónde estamos...?"
    a "No recuerdo nada."
    m "Solo sé que algo va a pasar..."
    e "Alguien morirá en 5 días."

    "Un escalofrío recorre el lugar."

    call screen mapa

label salon:
    scene bg salon
    with fade

    call personajes from _call_personajes_1

    if dia == 1:
        menu:
            "Explorar sofá":
                p "El sofá está polvoriento."
                a "No hay nada aquí."
                m "Solo recuerdos borrosos."
                e "Mejor sigamos."
                call avanzar_accion from _call_avanzar_accion
                call screen mapa

            "Mirar ventanas":
                p "Las ventanas muestran el jardín."
                a "No recuerdan nada."
                m "Todo parece normal."
                e "Pero hay tensión."
                call avanzar_accion from _call_avanzar_accion_1
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 2:
        menu:
            "Revisar estantería":
                p "Libros viejos y polvo."
                a "Nada interesante."
                m "Quizá algo se esconda."
                e "Mejor buscar más tarde."
                call avanzar_accion from _call_avanzar_accion_2
                call screen mapa

            "Explorar cuadros":
                p "Los cuadros están descoloridos."
                a "No ayudan a recordar."
                m "Solo vemos escenas pasadas."
                e "Nada más."
                call avanzar_accion from _call_avanzar_accion_3
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 3:
        menu:
            "Examinar chimenea":
                p "El fuego no queda."
                a "Solo cenizas."
                m "Parece que alguien intentó ocultar algo."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_4
                call screen mapa

            "Buscar pistas":
                p "No encontramos nada nuevo."
                a "Quizá otro día."
                m "Pero algo nos observa."
                e "Lo sentimos."
                call avanzar_accion from _call_avanzar_accion_5
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 4:
        menu:
            "Revisar alfombra":
                p "Nada debajo."
                a "Solo polvo."
                m "Quizá nos miente la memoria."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_6
                call screen mapa

            "Mirar muebles":
                p "Todo está intacto."
                a "No hay pistas."
                m "Quizá en otra habitación."
                e "Mejor irnos."
                call avanzar_accion from _call_avanzar_accion_7
                call screen mapa

            "Volver":
                call screen mapa

    else:
        "Hoy no hay nada que hacer en el salón."
        call screen mapa
label cocina:
    scene bg cocina
    with fade

    call personajes from _call_personajes_2

    if dia == 1:
        menu:
            "Buscar la llave pequeña":
                if "Llave pequeña" not in inventario:
                    $ inventario.append("Llave pequeña")
                    p "¡Encontré una llave pequeña!"
                    a "Perfecto, nos será útil."
                    m "Sí, puede abrir algo."
                    e "Guárdala, puede ser importante."
                else:
                    p "Ya tenemos la llave pequeña."
                call avanzar_accion from _call_avanzar_accion_8
                call screen mapa

            "Abrir armario":
                if "Llave pequeña" in inventario:
                    if "Pala" not in inventario:
                        $ inventario.append("Pala")
                        p "La llave abre el armario."
                        a "Hay herramientas."
                        m "Encontré una pala."
                        e "Nos servirá fuera."
                    else:
                        p "El armario está vacío."
                else:
                    p "El armario está cerrado."
                    a "Necesitamos una llave."
                call avanzar_accion from _call_avanzar_accion_9
                call screen mapa

            "Examinar horno":
                jump puzzle_horno

            "Mirar fregadero":
                p "Solo hay platos viejos."
                a "Nada útil."
                m "Sigamos buscando."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_10
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 2:
        menu:
            "Buscar herramientas":
                if "Destornillador" not in inventario:
                    $ inventario.append("Destornillador")
                    p "Encontré un destornillador."
                    a "Perfecto."
                    m "Puede servir."
                    e "Guárdalo."
                else:
                    p "Ya revisamos aquí."
                call avanzar_accion from _call_avanzar_accion_11
                call screen mapa

            "Examinar suelo":
                p "El suelo está quemado."
                a "Algo explotó aquí."
                m "El fuego fue muy fuerte."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_12
                call screen mapa

            "Abrir nevera":
                p "La nevera está vacía."
                a "Después de tantos años..."
                m "Nada queda."
                e "Sigamos."
                call avanzar_accion from _call_avanzar_accion_13
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 3:
        menu:
            "Examinar horno":
                jump puzzle_horno

            "Buscar documentos":
                if "Codigo caja" not in inventario:
                    $ inventario.append("Codigo caja")
                    p "Encontré un papel."
                    a "Parece un código."
                    m "Podría abrir algo."
                    e "Guárdalo."
                else:
                    p "Ya revisamos aquí."
                call avanzar_accion from _call_avanzar_accion_14
                call screen mapa

            "Examinar cocina":
                p "El fuego destruyó gran parte de la cocina."
                a "Pero algo empezó aquí."
                m "Eso parece."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_15
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 4:
        menu:
            "Examinar armarios":
                p "Solo hay cenizas."
                a "El incendio fue muy fuerte."
                m "No queda nada."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_16
                call screen mapa

            "Buscar pistas":
                p "Tal vez haya algo más."
                a "Este lugar guarda secretos."
                m "Muchos."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_17
                call screen mapa

            "Volver":
                call screen mapa

    else:
        menu:
            "Examinar cocina":
                p "La cocina está completamente destruida."
                a "Pero ya sabemos la verdad."
                m "El incendio no fue un accidente."
                e "No."
                call avanzar_accion from _call_avanzar_accion_18
                call screen mapa

            "Volver":
                call screen mapa

label puzzle_horno:
    scene bg cocina
    with fade

    call personajes from _call_personajes_3

    p "El horno tiene un panel."
    a "Parece un código."
    m "Probemos."

    $ codigo = renpy.input("Introduce el código (3 dígitos)").strip()

    if codigo == "314":
        if "Nota incendio" not in inventario:
            $ inventario.append("Nota incendio")
            p "Se abrió."
            a "Hay una nota."
            m "Habla del incendio."
            e "Esto es importante."
        else:
            p "El horno ya está abierto."
    else:
        p "Código incorrecto."
        a "Ese no es."
        m "Probemos otro."
        e "Sí."

    call avanzar_accion from _call_avanzar_accion_19
    call screen mapa

label atico:
    scene bg attic
    with fade

    call personajes from _call_personajes_4

    if dia == 1:
        menu:
            "Buscar entre cajas":
                p "Hay muchas cajas."
                a "Están llenas de cosas viejas."
                m "Nada importante."
                e "Sigamos."
                call avanzar_accion from _call_avanzar_accion_20
                call screen mapa

            "Examinar ventana":
                p "Desde aquí se ve el jardín."
                a "El incendio se extendió rápido."
                m "Muy rápido."
                e "Algo lo alimentó."
                call avanzar_accion from _call_avanzar_accion_21
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 2:
        menu:
            "Abrir caja cerrada":
                jump puzzle_caja

            "Examinar techo":
                p "El techo está muy dañado."
                a "Hay marcas extrañas..."
                m "Parecen números..."
                e "...3 y 2..."
                p "¿Estaban relacionados con algo?"
                call avanzar_accion from _call_avanzar_accion_22
                call screen mapa

            "Buscar documentos":
                if "Nota extraña" not in inventario:
                    $ inventario.append("Nota extraña")
                    p "Encontré una nota."
                    a "Está quemada."
                    m "Habla de gasolina."
                    e "Eso es sospechoso."
                else:
                    p "Ya revisamos aquí."
                call avanzar_accion from _call_avanzar_accion_23
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 3:
        menu:
            "Examinar biblioteca":
                if "Libro viejo" not in inventario:
                    $ inventario.append("Libro viejo")
                    p "Encontré un libro."
                    a "Habla de la casa."
                    m "Es muy antiguo."
                    e "Puede tener pistas."
                else:
                    p "Ya revisamos los libros."
                call avanzar_accion from _call_avanzar_accion_24
                call screen mapa

            "Abrir caja cerrada":
                jump puzzle_caja

            "Volver":
                call screen mapa

    elif dia == 4:
        menu:
            "Examinar ático":
                p "Este lugar da miedo."
                a "Demasiados recuerdos."
                m "El incendio empezó cerca."
                e "Estoy seguro."
                call avanzar_accion from _call_avanzar_accion_25
                call screen mapa

            "Buscar pistas":
                p "Tal vez haya algo más."
                a "La casa guarda secretos."
                m "Muchos."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_26
                call screen mapa

            "Volver":
                call screen mapa

    else:
        menu:
            "Examinar ático":
                p "Todo está destruido."
                a "Pero ahora sabemos la verdad."
                m "El incendio no fue un accidente."
                e "No."
                call avanzar_accion from _call_avanzar_accion_27
                call screen mapa

            "Volver":
                call screen mapa
label puzzle_caja:
    scene bg attic
    with fade

    call personajes from _call_personajes_5

    p "La caja tiene números grabados..."
    a "Pero están dañados."
    m "Solo se ven algunos..."
    e "Parece: 4 _ 1 _"

    p "Nos faltan dos números."

    $ codigo = renpy.input("Completa el código (4 números)").strip()

    if codigo == "4312":
        if "Diario" not in inventario:
            $ inventario.append("Diario")
            p "La caja se abrió."
            a "Hay un diario."
            m "Habla del incendio."
            e "Esto explica muchas cosas."
        else:
            p "La caja ya está abierta."
    else:
        p "Código incorrecto."
        a "Ese no es."
        m "Busquemos pistas."
        e "Sí."

    call avanzar_accion from _call_avanzar_accion_28
    call screen mapa
label sotano:
    scene bg basement
    with fade

    call personajes from _call_personajes_6

    if dia == 1:
        menu:
            "Examinar paredes":
                p "Las paredes están muy quemadas."
                a "El fuego llegó hasta aquí."
                m "El sótano fue uno de los peores lugares."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_29
                call screen mapa

            "Buscar herramientas":
                p "Solo hay chatarra."
                a "Nada útil."
                m "Sigamos buscando."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_30
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 2:
        menu:
            "Revisar generador":
                jump puzzle_generador

            "Examinar suelo":
                p "El suelo está lleno de ceniza."
                a "El incendio fue brutal."
                m "Sí."
                e "Muy fuerte."
                call avanzar_accion from _call_avanzar_accion_31
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 3:
        menu:
            "Revisar generador":
                jump puzzle_generador

            "Buscar pistas":
                p "Hay cables por todas partes."
                a "Algo controlaba la electricidad."
                m "Quizá el generador."
                e "Probemos."
                call avanzar_accion from _call_avanzar_accion_32
                call screen mapa

            "Volver":
                call screen mapa

    elif dia == 4:
        menu:
            "Examinar generador":
                jump puzzle_generador

            "Examinar paredes":
                p "Hay grietas en la pared."
                a "Podría haber algo detrás."
                m "Tal vez un pasaje."
                e "No sería raro."
                call avanzar_accion from _call_avanzar_accion_33
                call screen mapa

            "Volver":
                call screen mapa

    else:
        menu:
            "Examinar sótano":
                p "Este lugar es aterrador."
                a "Pero ya sabemos lo que pasó."
                m "El incendio no fue un accidente."
                e "No."
                call avanzar_accion from _call_avanzar_accion_34
                call screen mapa

            "Volver":
                call screen mapa
label puzzle_generador:
    scene bg basement
    with fade

    call personajes from _call_personajes_7

    if generador:
        p "El generador ya funciona."
        a "No necesitamos tocarlo."
        m "Sí."
        e "Volvamos."
        call screen mapa

    else:
        p "El generador está apagado."
        a "Tiene tres cables."
        m "Hay que conectar el correcto."
        e "Probemos."

        menu:
            "Cable rojo":
                p "Nada ocurre."
                a "Ese no era."
                m "Probemos otro."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_35
                call screen mapa

            "Cable azul":
                $ generador = True
                p "¡Funciona!"
                a "El generador arrancó."
                m "Escuché algo abrirse."
                e "Tal vez una puerta."
                call avanzar_accion from _call_avanzar_accion_36
                call screen mapa

            "Cable verde":
                p "Saltaron chispas."
                a "Ese no era."
                m "Probemos otro."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_37
                call screen mapa
label sotano_inferior:
    scene bg basement_lower
    with fade

    call personajes from _call_personajes_8

    if not generador:
        p "Está demasiado oscuro."
        a "Necesitamos electricidad."
        m "Tal vez el generador nos ayude."
        e "Sí."
        call screen mapa

    else:
        if not tunel:
            menu:
                "Examinar pared":
                    p "Hay una grieta."
                    a "Parece una puerta."
                    m "Está atornillada."
                    e "Necesitamos herramientas."
                    call avanzar_accion from _call_avanzar_accion_38
                    call screen mapa

                "Usar destornillador":
                    if "Destornillador" in inventario:
                        $ tunel = True
                        p "Quité los tornillos."
                        a "La pared se movió."
                        m "Hay un túnel."
                        e "Esto es extraño."
                    else:
                        p "Necesitamos un destornillador."
                    call avanzar_accion from _call_avanzar_accion_39
                    call screen mapa

                "Volver":
                    call screen mapa
        else:
            menu:
                "Entrar al túnel":
                    jump sala_secreta

                "Examinar túnel":
                    p "El túnel continúa."
                    a "No sabemos a dónde lleva."
                    m "Pero parece importante."
                    e "Seguro."
                    call avanzar_accion from _call_avanzar_accion_40
                    call screen mapa

                "Volver":
                    call screen mapa
label sala_secreta:
    scene bg basement_lower
    with fade

    call personajes from _call_personajes_9

    p "Esta habitación..."
    a "Estaba escondida."
    m "Aquí empezó todo."
    e "Estoy seguro."

    if "Restos gasolina" in inventario:
        p "La gasolina..."
        a "La usaron para iniciar el fuego."
        m "Entonces fue provocado."
        e "Sí."

    if "Diario" in inventario:
        p "El diario lo confirma."
        a "Todos estábamos aquí."
        m "Todos participamos en algo."
        e "Pero alguien encendió el fuego."

    p "La casa nos está mostrando la verdad..."

    call avanzar_accion from _call_avanzar_accion_41
    call screen mapa
label jardin:
    scene bg garden
    with fade

    call personajes from _call_personajes_10

    if dia == 2 or dia == 3 or dia == 4:
        menu:
            "Cavar":
                jump minijuego_excavar

            "Examinar jardín":
                p "El jardín está lleno de ceniza."
                a "Todo quedó destruido."
                m "El incendio fue enorme."
                e "Sí."
                call avanzar_accion from _call_avanzar_accion_42
                call screen mapa

            "Volver":
                call screen mapa

    else:
        menu:
            "Examinar jardín":
                p "El jardín está completamente destruido."
                call avanzar_accion from _call_avanzar_accion_43
                call screen mapa

            "Volver":
                call screen mapa



label minijuego_excavar:
    scene bg garden
    call personajes from _call_personajes_11

    if "Pala" not in inventario:
        "Necesitamos una pala para cavar."
        return

    "Puedes cavar en varios puntos del jardín."

    # Inicializamos el diccionario de excavaciones si no existe o si se sobrescribió
    if not hasattr(store, "excavaciones") or not isinstance(store.excavaciones, dict):
        $ excavaciones = {1:0, 2:0, 3:0}

    jump elegir_punto


label elegir_punto:
    menu:
        "Punto 1":
            $ punto = 1
            jump cavar
        "Punto 2":
            $ punto = 2
            jump cavar
        "Punto 3":
            $ punto = 3
            jump cavar
        "Volver al mapa":
            return


label cavar:
    # Incrementamos el contador del punto seleccionado
    $ excavaciones[punto] += 1

    if punto == 1:
        if excavaciones[punto] == 1:
            "Cavamos un poco la tierra... hay raíces y tierra húmeda."
        else:
            "Aquí ya hemos cavado antes, no encontramos nada nuevo."
    elif punto == 2:
        if excavaciones[punto] == 1:
            if "Restos gasolina" not in inventario:
                $ inventario.append("Restos gasolina")
                "¡Encontramos restos de gasolina!"
            else:
                "Aquí ya hemos encontrado algo."
        else:
            "El suelo está duro, no encontramos nada más."
    elif punto == 3:
        "El suelo está duro aquí, no hay nada más."

    # Volvemos al menú para seguir cavando
    jump elegir_punto
label escena_final:
    scene bg basement_lower
    with fade

    call personajes from _call_personajes_12

    p "Todo encaja..."
    a "El incendio..."
    m "No fue un accidente."
    e "Nunca lo fue."

    if "Restos gasolina" in inventario:
        p "La gasolina lo confirma."
        a "Alguien lo planeó."

    if "Diario" in inventario:
        m "El diario dice la verdad..."
        e "Estábamos todos aquí."

    p "Pero hay algo más..."
    a "Siento que ya vivimos esto."
    m "Como si lo hubiéramos olvidado."
    e "O como si alguien nos obligara a recordarlo."

    "El aire se vuelve frío."

    p "La casa..."
    a "Nos está juzgando."
    m "Quiere que digamos la verdad."
    e "Toda la verdad."

    jump decision_final
label decision_final:
    scene bg black
    with fade

    "Una voz susurra..."

    "¿QUIÉN FUE?"

    menu:
        "Pol fue el culpable":
            jump final_pol

        "Andy fue el culpable":
            jump final_andy

        "Martí fue el culpable":
            jump final_marti

        "Todos fueron culpables":
            jump final_todos

        "Nadie recuerda la verdad":
            jump final_secreto
label final_pol:
    scene bg black
    with fade

    show screen inventario
    call personajes from _call_personajes_13

    p "Fui yo..."
    p "Yo encendí el fuego."

    a "Pol..."
    m "¿Por qué?"

    p "Era una broma..."
    p "Solo quería asustaros..."

    e "Mataste a alguien."

    "Silencio."

    p "No... no era mi intención..."

    "La casa cruje."

    "La voz susurra: 'MENTIRA'"

    "Las luces se apagan."

    "FINAL 1 — LA NEGACIÓN"

    $ renpy.quit()

label final_andy:
    scene bg black
    with fade

    show screen inventario
    call personajes from _call_personajes_14

    a "Fui yo."

    p "Andy..."
    m "Lo sabías."

    a "Quería ver qué pasaba."
    a "Quería sentir algo."

    e "Y lo sentiste."

    a "Sí..."
    a "Cuando todo ardía..."

    "Silencio incómodo."

    "La casa tiembla."

    "FINAL 2 — EL CAOS"

    $ renpy.quit()

label final_marti:
    scene bg black
    with fade

    show screen inventario
    call personajes from _call_personajes_15

    m "Fui yo..."

    p "¿Qué?"
    a "No..."

    m "Yo traje la gasolina."

    e "Entonces tú empezaste todo."

    m "No..."
    m "Pero sabía lo que iba a pasar."

    "Silencio."

    "FINAL 3 — EL CÓMPLICE"

    $ renpy.quit()

label final_todos:
    scene bg black
    with fade

    show screen inventario
    call personajes from _call_personajes_16

    p "No fue uno solo..."
    a "Todos participamos."
    m "Todos sabíamos lo que hacíamos."
    e "Y nadie lo detuvo."

    p "La gasolina..."
    a "La idea..."
    m "El fuego..."

    "Silencio largo."

    "La casa deja de crujir."

    "La voz desaparece."

    "Habéis dicho la verdad."

    "FINAL 4 — LA VERDAD"

    $ renpy.quit()

label final_secreto:
    scene bg black
    with fade

    "Nadie responde."

    p "No lo recuerdo..."
    a "Yo tampoco..."
    m "Es imposible..."
    e "Algo falla..."

    "La casa tiembla violentamente."

    "Las paredes susurran."

    "REINICIANDO..."

    scene bg salon
    with fade

    show screen inventario
    call personajes from _call_personajes_17  # Muestra a los personajes en sus posiciones

    p "¿Dónde estamos...?"
    a "No recuerdo nada."
    m "Solo sé que algo va a pasar..."
    e "Alguien morirá en 5 días."

    "TODO EMPIEZA DE NUEVO."

    "FINAL SECRETO — BUCLE"

    $ renpy.quit()
