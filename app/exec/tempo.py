from kivy.clock import Clock
import time
"""
time - pega como referência uma data (1º de Janeiro de 1970) e retorna
o número de segundos que se passaram desde essa data (chama a função do SO
de pegar o tempo atual em segundos)
"""

class Tempo:
    def __init__(self, bloco, on_update=None, on_troca=None, on_save=None):

        #Lista/dict da qual irá tirar os tempos
        self.bloco = bloco

        #Índice de leitura dos tempos
        self.index = 0

        #Flag de tempo rodando
        self.rodando = False

        #Início atual do bloco (em formato time) - em que horário iniciou?
        self.inicio = 0
        #Fim do ciclo do bloco (em formato time) - em que horário pausou?
        self.pausado = 0

        #Registros de início do timer e final do timer
        self.inicio_geral = 0
        self.fim_geral = 0

        #Evento de iniciar/pausar o timer
        self.evento = None

        self.on_update = on_update
        self.on_troca = on_troca
        self.on_save = on_save

    # ▶️ iniciar
    def iniciar(self):
        #Se não estiver rodando
        if not self.rodando:
            #Se for o primeiro item, e o tempo de início ainda não tiver sido alterado, configura o tempo de início geral
            if self.index == 0 and self.inicio == 0:
                self.inicio_geral = time.time()
            self.rodando = True
            #Ao iniciar ==> tempo atual - 0
            #Após pausado ==> tempo atual - tempo pausado
            self.inicio = time.time() - self.pausado
            #Liga o evento
            self.evento = Clock.schedule_interval(self.atualizar, 1)

    # ⏸️ pausar
    def pausar(self):
        if self.rodando:
            self.rodando = False
            #Tempo pausado = tempo atual - tempo em que o timer iniciou
            self.pausado = time.time() - self.inicio
            Clock.unschedule(self.evento)

    # 🔁 atualizar
    def atualizar(self, dt):

        #Se a lista recebida for uma lista com várias sessões (não um dict, como aula_x)
        if type(self.bloco) != dict:
            bloco = self.bloco[self.index]

        #Se a lista recebida NÃO for uma lista (retorno de aula_x)
        else:
            bloco = self.bloco

        #Tempo que passou desde o início (na atualização!!!!)
        tempo_decorrido = time.time() - self.inicio
        # Cálculo de SEGUNDOS da aula
        duracao = self._duracao(bloco)
        #Tempo decorrido da aula
        restante = int(duracao - tempo_decorrido)

        # callback UI
        if self.on_update:
            self.on_update(bloco, restante, self._formatar_tempo(restante))

    # próxima sessão
    def proxima(self):
        if self.index < len(self.bloco) - 1:

            #Salvar dados da aula para leitura na tela de relatório (chamada recursiva sem alteração de index)
            if self.on_save:
                self.on_save(self.bloco[self.index])

            self.index += 1
            self.inicio = time.time()
            self.pausado = 0

            if self.on_troca:
                self.on_troca(self.bloco[self.index])

        elif self.index == len(self.bloco) - 1:
            self.index += 1

            if self.on_troca:
                self.on_troca(self.bloco[self.index])
                        

    # duração em segundos (diferente do padrão do func - pega da sessão & retorna em SEGUNDOS)
    def _duracao(self, sessao):
        h1, m1 = map(int, sessao["Inicio"].split(":"))
        h2, m2 = map(int, sessao["Fim"].split(":"))

        return (h2*60 + m2 - (h1*60 + m1)) * 60

    # 🕒 formatação HH:MM:SS (com negativo)
    def _formatar_tempo(self, segundos):
        sinal = "-" if segundos < 0 else ""
        segundos = abs(segundos)

        h = segundos // 3600
        m = (segundos % 3600) // 60
        s = segundos % 60

        return f"{sinal}{h:02d}:{m:02d}:{s:02d}"