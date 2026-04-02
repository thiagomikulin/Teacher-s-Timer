#De 00:00 para 0000
def duracao_aula(inicio, fim):
    h1, m1 = map(int, inicio.split(":"))
    h2, m2 = map(int, fim.split(":"))

    minutos =  (h2 * 60 + m2) - (h1 * 60 + m1)
    return minutos

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

#De 0000 para 0h0min
def formatar_duracao(minutos):
    horas = minutos // 60
    mins = minutos % 60

    if horas > 0 and mins > 0:
        return f"{horas}h{mins:02d}"
    elif horas > 0:
        return f"{horas}h"
    else:
        return f"{mins}min"

    
#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

def valido(hora):
    try:
        h, m = map(int, hora.split(":"))
        return 0 <= h < 24 and 0 <= m < 60 and len(hora) == 5
    except:
        return False
    
#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

def hex_to_rgba(hex):
    hex = hex.lstrip('#')
    r, g, b = [int(hex[i:i+2], 16)/255 for i in (0, 2, 4)]
    vivo = (r,g,b,1)
    #vivo = brighten_color((r, g, b, 1))
    return vivo

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

def brighten_color(color, factor=1.2):
    r, g, b, a = color
    r = min(r * factor, 1)
    g = min(g * factor, 1)
    b = min(b * factor, 1)
    return (r, g, b, a)

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

def campo_vazio(texto):
    return not texto.strip()

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

def validar_input(input_widget, valido):
    if valido:
        input_widget.background_color = (1,1,1,1)  # branco
    else:
        input_widget.background_color = (1,0.6,0.6,1)  # vermelho claro

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/
    
def cortar_texto(texto, limite=40):
    return texto[:limite] + "..." if len(texto) > limite else texto

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

#De 0h0min para 0000
def text_to_min(text):
    texto = text.strip()
    horas = 0
    minutos = 0

    #Se tiver horas no texto
    if 'h' in texto:
        #Divide pelo h
        partes = texto.split('h')
        #As horas serão o primeiro elemento
        horas = int(partes[0]) if partes[0] else 0
        #Se tiver mais de 1 elemento
        if len(partes) > 1 and partes[1] and partes[1] != '':
            minutos = int(partes[1].replace("min", "")) if partes[1] else 0

    elif 'min' in texto:
        minutos = int(texto.replace("min", ""))

    return horas * 60 + minutos

#De 0000 para 00:00
def num_to_time(tempo):
    horas = tempo // 60
    minutos = tempo % 60
    if horas < 10:
        str_hora = f'0{horas}'
    else:
        str_hora = str(horas)
    if minutos < 10:
        str_min = f'0{minutos}'
    else:
        str_min = str(minutos)
    return f'{str_hora}:{str_min}:00'