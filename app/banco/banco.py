import sqlite3

from app.exec.func import valido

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
        SELECT nome, inicio, fim, cor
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
