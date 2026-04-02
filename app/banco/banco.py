import sqlite3
from datetime import datetime

from app.exec.func import valido, duracao_aula

class BdAulas:
    #Ao inicializar a classe, conecta com o arquivo e cria/conecta com as tabelas
    def __init__(self):
        self.aulas = list()
        self.aula_x = dict()
        self.conn = sqlite3.connect("app/banco/aulas.db")
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.create_tables()

    #Cria as tabelas (com cascade de delete das sessões com as aulas - se aula for excluida, exclui sessões vinculadas)
    def create_tables(self):
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS aulas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            inicio TEXT,
            fim TEXT,
            cor TEXT
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS sessoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aula_id INTEGER,
            nome TEXT,
            inicio TEXT,
            fim TEXT,
            cor TEXT,
            FOREIGN KEY(aula_id) REFERENCES aulas(id) ON DELETE CASCADE
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS relatorio_aula (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aula_id INTEGER,
            data DATE,
            tempo_total INTEGER,
            tempo_planejado INTEGER,
            observacoes TEXT,
            FOREIGN KEY(aula_id) REFERENCES aulas(id) ON DELETE CASCADE
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS relatorio_sessao (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            relatorio_id INTEGER,
            sessao_id INTEGER,
            tempo_total INTEGER,
            tempo_planejado INTEGER,
            FOREIGN KEY(relatorio_id) REFERENCES relatorio_aula(id) ON DELETE CASCADE
            FOREIGN KEY(sessao_id) REFERENCES sessoes(id) ON DELETE CASCADE
        )
        """)

#AULAS
    #Create
    def add_aula(self, nome, inicio, fim, cor):

        if not nome or not inicio or not fim:
            raise ValueError("Campos obrigatórios vazios")

        if not valido(inicio) or not valido(fim):
            raise ValueError("Horário inválido")
        
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO aulas (nome, inicio, fim, cor) VALUES (?, ?, ?, ?)",
            (nome, inicio, fim, cor)
        )
        self.conn.commit()
        return cursor.lastrowid

    #Read
    def get_aulas(self):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT 
            id AS ID,
            nome AS Nome,
            inicio AS Inicio,
            fim AS Fim,
            cor as Cor
        FROM aulas
        ORDER BY id
        """)
        dados = cursor.fetchall()
        return [dict(linha) for linha in dados]
    
    def get_aula_x(self, id):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT id, nome, inicio, fim, cor
        FROM aulas
        WHERE id = ?
        ORDER BY id
        """, (str(id),))
        dado = cursor.fetchone()
        return dict(dado) if dado else None

    #Update
    def update_aula(self, id, novo_titulo, novo_inicio, novo_fim, nova_cor):


        if not novo_titulo or not novo_inicio or not novo_fim:
            raise ValueError("Campos obrigatórios vazios")

        if not valido(novo_inicio) or not valido(novo_fim):
            raise ValueError("Horário inválido")

        cursor = self.conn.cursor()
        cursor.execute("""
        UPDATE aulas
        SET nome = ?, inicio = ?, fim = ?, cor=?
        WHERE id = ?
        """, (novo_titulo, novo_inicio, novo_fim, nova_cor, id))
        self.conn.commit()

    def delete_aula(self, id):
        cursor = self.conn.cursor()
        cursor.execute("""
        DELETE FROM aulas
        WHERE id = ?
        """, (id,))
        self.conn.commit()

#SESSÕES

    def add_sessao(self, dados:dict):

        obrigatorios = ['aula_id', 'nome', 'inicio', 'fim', 'cor']

        for chave in obrigatorios:
            if chave not in dados:
                raise ValueError(f'Falta a chave {chave}')

        if dados["aula_id"] <= 0:
            return 

        aula_id = dados["aula_id"]
        nome = dados["nome"]
        inicio = dados["inicio"]
        fim = dados["fim"]
        cor = dados["cor"]

        #Validação de existência
        if not nome or not inicio or not fim:
            raise ValueError("Campos obrigatórios vazios")

        if not valido(inicio) or not valido(fim):
            raise ValueError("Horário inválido")



        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO sessoes (aula_id, nome, inicio, fim, cor) VALUES (?, ?, ?, ?, ?)",
            (aula_id, nome, inicio, fim, cor)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_sessoes(self, aula_id):
        result_query = self.conn.execute(
            "SELECT * FROM sessoes WHERE aula_id = ? ORDER BY inicio",
            (aula_id,)
        ).fetchall()
        return [dict(row) for row in result_query]
    
    def get_sessao_x(self, id):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT * FROM sessoes WHERE id = ? ORDER BY inicio
        """, (id,))
        resultado = cursor.fetchone()
        return dict(resultado) if resultado else None

    def update_sessoes(self, dados:dict):
        obrigatorios = ['id','aula_id', 'nome', 'inicio', 'fim', 'cor']

        for chave in obrigatorios:
            if chave not in dados:
                raise ValueError(f'Falta a chave {chave}')

        id = dados['id']
        aula_id = dados["aula_id"]
        nome = dados["nome"]
        inicio = dados["inicio"]
        fim = dados["fim"]
        cor = dados["cor"]


        if not nome or not inicio or not fim:
            raise ValueError("Campos obrigatórios vazios")

        if not valido(inicio) or not valido(fim):
            raise ValueError("Horário inválido")

        self.conn.execute("""
            UPDATE sessoes 
            SET nome=?, inicio=?, fim=?, cor=?
            WHERE id = ? AND aula_id=? 
            """,
            (nome, inicio, fim, cor, id, aula_id)
        )
        self.conn.commit()
    
    def delete_sessao(self, id_secao):
        cursor = self.conn.cursor()
        cursor.execute("""
        DELETE FROM sessoes
        WHERE id = ?
        """, (id_secao,))
        self.conn.commit()

    def get_aula_from_sessao(self, id_sessao):
        cursor = self.conn.cursor()
        cursor.execute("""

        SELECT aula_id FROM sessoes WHERE id = ?
        """, (id_sessao,))
        dado = cursor.fetchone()
        return dict(dado) if dado else None


#RELATÓRIOS AULA
    #Create
    def criar_relatorio_aula(self, dados_aula, tempo_use:int):
        aula_id = dados_aula['id']
        tempo_usado = tempo_use
        print(tempo_usado)
        tempo_total = duracao_aula(dados_aula['inicio'], dados_aula['fim'])
        data = datetime.today().strftime('%Y-%m-%d')
        cursor = self.conn.cursor()
        cursor.execute("""
        INSERT INTO relatorio_aula (aula_id, data, tempo_total, tempo_planejado) VALUES (?, ?, ?, ?)
        """, (aula_id, data, tempo_total, tempo_usado))
        self.conn.commit()
        return cursor.lastrowid

    #Read
    def get_relatorios_aula(self, aula_id):
        cursor = self.conn.cursor()
        cursor.execute("""SELECT * FROM relatorio_aula WHERE aula_id = ?""", (aula_id,))
        dados_aula = cursor.fetchall()
        return [dict(linha) for linha in dados_aula] if dados_aula else None

    #Delete
    #Update (só das observações)

#RELATÓRIOS SESSÕES
    #Create
    def criar_relatorio_sessoes(self, id_relatorio_bd, dados_relatorio):
        cursor = self.conn.cursor()
        for sessao in dados_relatorio:
            sessao_bd = self.get_sessao_x(sessao['id'])
            tempo_planejado = duracao_aula(sessao_bd['inicio'], sessao_bd['fim'])
            cursor.execute("""INSERT INTO relatorio_sessao 
                       (relatorio_id, sessao_id, tempo_total, tempo_planejado)
                       VALUES (?, ?, ?, ?)
            """, (id_relatorio_bd, sessao['id'], sessao['tempo_total'], tempo_planejado))
            self.conn.commit()


    #Read
    def get_relatorio_sessoes(self, relatorio_id):
        cursor=self.conn.cursor()
        cursor.execute("""
            SELECT * FROM relatorio_sessao rs
            INNER JOIN sessoes se
            on rs.sessao_id = se.id
            WHERE rs.relatorio_id=?
            """, (relatorio_id, ))
        res = cursor.fetchall()
        return [dict(linha) for linha in res]
        
    #Delete