import sqlite3
from datetime import datetime

from app.exec.func import valido, duracao_aula_to_min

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
            tempo_restante INTEGER,
            tempo_planejado INTEGER,
            observacoes TEXT,
            FOREIGN KEY(aula_id) REFERENCES aulas(id) ON DELETE CASCADE
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS relatorio_sessao (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            relatorio_id INTEGER,
            sessao_id INTEGER,
            tempo_restante INTEGER,
            tempo_planejado INTEGER,
            cor TEXT,
            FOREIGN KEY(relatorio_id) REFERENCES relatorio_aula(id) ON DELETE CASCADE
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

        colunas = [desc[0] for desc in cursor.description]
        colunas.append('Opções')
        colunas.remove('Inicio')
        colunas.remove('Fim')
        colunas.insert(2, 'Horário')
        colunas.insert(3, 'Tempo')

        retorno = [dict(linha) for linha in dados]
        for i in retorno:    
            i['Opções'] = ['Iniciar Aula', 'Editar Aula', 'Relatório Aula', 'Excluir Aula']

        return colunas, retorno
    
    def get_aula_x(self, id):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT 
            id AS ID, 
            nome AS Nome, 
            inicio AS Inicio, 
            fim AS Fim, 
            cor AS Cor
        FROM aulas
        WHERE id = ?
        ORDER BY id
        """, (str(id),))
        dado = cursor.fetchone()
        retorno = dict(dado) if dado else None
        colunas = [desc[0] for desc in cursor.description]
        return colunas, retorno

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

        obrigatorios = ['ID da Aula', 'Nome', 'Inicio', 'Fim', 'Cor']

        for chave in obrigatorios:
            if chave not in dados:
                raise ValueError(f'Falta a chave {chave}')

        if dados["ID da Aula"] <= 0:
            return 

        aula_id = dados["ID da Aula"]
        nome = dados["Nome"]
        inicio = dados["Inicio"]
        fim = dados["Fim"]
        cor = dados["Cor"]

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
        cursor = self.conn.cursor()
        cursor.execute(
            """
            SELECT
                id AS "ID",
                aula_id AS "ID da Aula",
                nome AS "Nome",
                inicio AS "Inicio",
                fim AS "Fim",
                cor AS "Cor"
            FROM sessoes WHERE aula_id = ? ORDER BY inicio
            """,
            (aula_id,)
        )
        dados = cursor.fetchall()
        if not dados:
            colunas = ['ID', 'Nome', 'Inicio', 'Fim', 'Cor',]
        else:
            colunas = [desc[0] for desc in cursor.description]
        colunas.insert(colunas.index('Fim')+1, 'Tempo')
        colunas.insert(colunas.index('Cor')+1, 'Opções')
        retorno = [dict(row) for row in dados]
        for i in retorno:
            i['Tempo'] = '0h0'
            i['Opções'] = ['Excluir Sessão']
        return colunas, retorno
    
    def get_sessao_x(self, id):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT * FROM sessoes WHERE id = ? ORDER BY inicio
        """, (id,))
        resultado = cursor.fetchone()
        return dict(resultado) if resultado else None

    def update_sessoes(self, dados:dict):
        obrigatorios = ['ID','ID da Aula', 'Nome', 'Inicio', 'Fim', 'Cor']

        for chave in obrigatorios:
            if chave not in dados:
                raise ValueError(f'Falta a chave {chave}')

        id = dados['ID']
        aula_id = dados["ID da Aula"]
        nome = dados["Nome"]
        inicio = dados["Inicio"]
        fim = dados["Fim"]
        cor = dados["Cor"]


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
    def criar_relatorio_aula(self, dados_aula):
        aula_id = dados_aula['ID da Aula']
        tempo_restante = dados_aula['Tempo Restante']
        tempo_planejado = dados_aula['Tempo Planejado']
        data = datetime.today().strftime('%Y-%m-%d')
        cursor = self.conn.cursor()
        cursor.execute("""
        INSERT INTO relatorio_aula (aula_id, data, tempo_restante, tempo_planejado) VALUES (?, ?, ?, ?)
        """, (aula_id, data, tempo_restante, tempo_planejado, ))
        self.conn.commit()
        return cursor.lastrowid

    #Read
    def get_relatorios_aula(self, aula_id):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT 
            id AS ID,
            aula_id AS "ID da Aula",
            data AS "Data",
            tempo_planejado AS "Tempo Planejado",
            tempo_restante AS "Tempo Restante"
        FROM relatorio_aula WHERE aula_id = ?""", (aula_id,))
        dados_aula = cursor.fetchall()
        colunas = [desc[0] for desc in cursor.description]
        colunas.append('Tempo Total')
        colunas.append('Opções')
        retorno = [dict(linha) for linha in dados_aula] if dados_aula else None
        if retorno:
            for i in retorno:
                i['Opções'] = ['Ver Relatório', 'Excluir Relatório']
        return colunas, retorno
    
    def get_relatorio_x(self, relatorio_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT
                au.nome AS 'Nome Aula',
                au.cor AS 'Cor',
                ra.data AS 'Data',
                ra.tempo_restante AS 'Tempo Restante (segundos)',
                ra.tempo_planejado AS 'Tempo Planejado (minutos)'
            from aulas au
            INNER JOIN relatorio_aula ra 
            ON au.id = ra.aula_id 
            WHERE ra.id = ?
        """, (relatorio_id,))
        dados = cursor.fetchone()
        return dict(dados) if dados else None

    #Delete

    def delete_relatorio(self, relatorio_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            DELETE FROM relatorio_aula
            WHERE id = ?
        """, (relatorio_id,))
        self.conn.commit()
    #Update (só das observações)

#RELATÓRIOS SESSÕES
    #Create
    def criar_relatorio_sessoes(self, id_relatorio_bd, dados_relatorio):
        cursor = self.conn.cursor()
        for sessao in dados_relatorio['Sessões']:
            nome = sessao['Nome']
            id_sessao = sessao['ID Sessão']
            tempo_restante = sessao['Tempo Restante']
            tempo_planejado = sessao['Tempo Planejado']
            cor = sessao['Cor']
            cursor.execute("""INSERT INTO relatorio_sessao 
                       (nome, relatorio_id, sessao_id, tempo_restante, tempo_planejado, cor)
                       VALUES (?, ?, ?, ?, ?, ?)
            """, (nome, id_relatorio_bd, id_sessao, tempo_restante , tempo_planejado, cor))
            self.conn.commit()


    #Read
    def get_relatorio_sessoes(self, relatorio_id):
        cursor=self.conn.cursor()
        cursor.execute("""
            SELECT 
                rs.id AS 'ID',
                rs.nome AS 'Nome',
                rs.tempo_planejado AS 'Tempo Planejado',
                rs.tempo_restante AS 'Tempo Restante',                
                rs.cor AS 'Cor'
            FROM relatorio_sessao rs
            where rs.relatorio_id = ?
            """, (relatorio_id, ))
        res = cursor.fetchall()
        retorno = [dict(linha) for linha in res]
        if len(retorno) < 1:
            colunas = ['Nome Sessão', 'Tempo Restante', 'Tempo Planejado', 'Cor']
        else:
            colunas = [desc[0] for desc in cursor.description]
        colunas.append('Tempo Total')
        return colunas, retorno
        
    #Delete