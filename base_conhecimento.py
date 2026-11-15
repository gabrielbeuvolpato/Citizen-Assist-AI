# base_conhecimento.py
import json
import os
from orientacao import Orientacao

# Dicionário de acentos
ACENTOS = {
    "á": "a", "à": "a", "ã": "a", "â": "a",
    "é": "e", "ê": "e",
    "í": "i",
    "ó": "o", "õ": "o", "ô": "o",
    "ú": "u",
    "ç": "c"
}


def normalizar(texto):
    """Remove acentos, pontuação, espaços extras e converte para minúsculas"""
    texto = texto.lower().strip()
    for letra, troca in ACENTOS.items():
        texto = texto.replace(letra, troca)
    for sinal in "?!.,;:()":
        texto = texto.replace(sinal, " ")
    return " ".join(texto.split())


class Orientacao:
    """Representa um registro individual da base de conhecimento"""

    def __init__(self, id, categoria, titulo, palavras_chave, resposta, documentos, onde, fonte, verificado_em):
        self.id = id
        self.categoria = categoria
        self.titulo = titulo
        self.palavras_chave = palavras_chave
        self.resposta = resposta
        self.documentos = documentos
        self.onde = onde
        self.fonte = fonte
        self.verificado_em = verificado_em

    def exibir(self):
        """Exibe os dados formatados da orientação na tela"""
        print(f"\n>> {self.titulo} [{self.categoria}]")
        print(self.resposta)
        if self.documentos:
            print("Documentos necessários:")
            for doc in self.documentos:
                print(f"  - {doc}")
        print(f"Onde: {self.onde}")
        print(f"Fonte: {self.fonte} (verificado em {self.verificado_em})")
        print("Aviso: este assistente NÃO é um canal oficial.")


class BaseConhecimento:
    """Gerencia o conjunto de orientações carregadas do arquivo JSON."""

    def __init__(self, caminho):
        self.caminho = caminho
        self.orientacoes = []  # Lista de objetos Orientacao[cite: 3]

    def carregar(self):
        """Lê o arquivo JSON e cria os objetos Orientacao. Trata erros se o arquivo estiver ausente ou corrompido"""
        if not os.path.exists(self.caminho):
            print(f"[Aviso] Arquivo '{self.caminho}' não encontrado. Iniciando com base vazia.")
            self.orientacoes = []
            return

        try:
            with open(self.caminho, "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
                self.orientacoes = []
                for item in dados:
                    orientacao = Orientacao(
                        id=item.get("id"),
                        categoria=item.get("categoria"),
                        titulo=item.get("titulo"),
                        palavras_chave=item.get("palavras_chave", []),
                        resposta=item.get("resposta"),
                        documentos=item.get("documentos", []),
                        onde=item.get("onde"),
                        fonte=item.get("fonte"),
                        verificado_em=item.get("verificado_em")
                    )
                    self.orientacoes.append(orientacao)
            print(f"Base de conhecimento carregada com sucesso! ({len(self.orientacoes)} orientações)")
        except (json.JSONDecodeError, Exception) as e:
            print(f"[Erro] O arquivo JSON está corrompido ou inválido: {e}. O programa continuará com base vazia.")
            self.orientacoes = []

    def categorias(self):
        """Retorna uma lista com todas as categorias únicas cadastradas"""
        return sorted(list(set(o.categoria for o in self.orientacoes)))

    def por_categoria(self, nome_categoria):
        """Retorna uma lista de orientações pertencentes a uma categoria específica"""
        norm_cat = normalizar(nome_categoria)
        return [o for o in self.orientacoes if normalizar(o.categoria) == norm_cat]

    def pontuar(self, pergunta):
        """Calcula a pontuação de cada orientação com base nas regras do projeto"""
        pergunta_norm = normalizar(pergunta)
        palavras_pergunta = pergunta_norm.split()

        pontuacoes = []
        for orientacao in self.orientacoes:
            pontos = 0

            # Regra: +3 pontos se a palavra-chave da orientação aparece na pergunta[cite: 5]
            for kw in orientacao.palavras_chave:
                if normalizar(kw) in pergunta_norm:
                    pontos += 3

            # Regra: +1 ponto para cada palavra da pergunta (4 letras ou mais) que aparece no título[cite: 5]
            titulo_norm = normalizar(orientacao.titulo)
            for palavra in palavras_pergunta:
                if len(palavra) >= 4 and palavra in titulo_norm:
                    pontos += 1

            pontuacoes.append((pontos, orientacao))

        # Ordena da maior para a menor pontuação[cite: 5]
        pontuacoes.sort(key=lambda x: x[0], reverse=True)
        return pontuacoes

    def buscar(self, pergunta):
        """Executa a busca inteligente retornando as tuplas (pontos, orientacao) ordenadas[cite: 3, 5]."""
        return self.pontuar(pergunta)