## =========================
## OPTIONS.RPY COMPLETO
## =========================

define config.name = _("El pueblo perdido")
define gui.show_name = True

## Resolución del juego
define config.screen_width = 1920
define config.screen_height = 1080

## Versión del juego
define config.version = "1.0"
define build.name = "Elpuebloperdido"

## Sonidos y música
define config.has_sound = True
define config.has_music = True
define config.has_voice = True

## Directorio de guardado
define config.save_directory = "Elpuebloperdido-1768819811"

## Icono
define config.window_icon = "gui/window_icon.png"

## Transiciones
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None

## Texto por defecto
define gui.text_size = 20  # tamaño de letra más juvenil

## =========================
## VENTANA COMPACTA PERSONALIZADA
## =========================
init python:
    # Estilo general para ventana pequeña
    style.small_window = Style(style.default)
    style.small_window.background = Solid("#FFFFFFAA")  # blanco semi-transparente
    style.small_window.xpadding = 15
    style.small_window.ypadding = 10
    style.small_window.left_margin = 0
    style.small_window.right_margin = 0
    style.small_window.top_margin = 0
    style.small_window.bottom_margin = 0

## =========================
## SCREEN DE DIALOGO PERSONALIZADO
## =========================
screen say_window(who, what):
    # Ventana compacta centrada abajo
    window:
        style "small_window"
        xalign 0.5
        yalign 1.0
        xmaximum 800
        ymaximum 150
        # Paddings internos
        xpadding 15
        ypadding 10

        # Nombre del personaje
        if who is not None:
            text who id "who" size 20 color "#000000"

        # Texto del diálogo
        text what id "what" size 20 color "#000000"

## =========================
## USAR EL SCREEN DE DIALOGO
## =========================

