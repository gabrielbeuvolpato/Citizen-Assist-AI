# assistente.py
import json
import os
import time
import csv


class Assistente:
    """Controla a interação com o cidadão, o histórico de atendimentos, os indicadores e a exportação"""

    def __init__(self, nome, base):
        self.nome = nome
        self.base = base  # Objeto BaseConhecimento (composição)[cite: 3]
        self.historico = []
        self.caminho_historico = "data/historico.json"
        self.caminho_csv = "data/atendimentos.csv"
        self.carregar_historico()

    def carregar_historico(self):
        """Carrega o histórico existente para não sobrescrever execuções anteriores."""
        if os.path.exists(self.caminho_historico):
            try:
                with open(self.caminho_historico, "r", encoding="utf-8") as f:
                    self.historico = json.load(f)
            except Exception:
                self.historico = []

    def salvar_historico_arquivo(self):
        """Salva o histórico atualizado em data/historico.json."""
        os.makedirs("data", exist_ok=True)
        try:
            with open(self.caminho_historico, "w", encoding="utf-8") as f:
                json.dump(self.historico, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"[Erro] Não foi possível salvar o histórico: {e}")

    def validar_dado_pessoal(self, texto):
        """
        Verifica se a pergunta contém dados pessoais (CPF, telefone, e-mail).
        """
        if "@" in texto:
            return False

        # Conta dígitos consecutivos para pegar CPFs, telefones, etc.
        digitos_consecutivos = 0
        for caractere in texto:
            if caractere.isdigit():
                digitos_consecutivos += 1
                if digitos_consecutivos >= 8:
                    return False
            else:
                digitos_consecutivos = 0
        return True

    def perguntar(self):
        """Realiza o atendimento por pergunta em texto livre com pontuação, confiança e registro"""
        while True:
            inicio = time.time()
            pergunta = input("\nDigite sua dúvida (0 para voltar): ").strip()

            if pergunta == "0":
                return

            if not pergunta:
                print("A pergunta não pode estar vazia.")
                continue

            # Regra de proteção de dados pessoais[cite: 4, 5]
            if not self.validar_dado_pessoal(pergunta):
                print("Atenção: não digite CPF, telefone ou e-mail. Reescreva.")
                continue

            # Busca as orientações pontuadas
            resultados = self.base.buscar(pergunta)

            encontrou = False
            id_orientacao = None
            tentativas = 1

            if resultados:
                melhor_pontos, melhor_orientacao = resultados[0]

                # Define o nível de confiança com base na pontuação[cite: 5]
                if melhor_pontos >= 6:
                    confianca = "ALTA"
                elif 3 <= melhor_pontos <= 5:
                    confianca = "MÉDIA"
                else:
                    confianca = "BAIXA"

                if melhor_pontos >= 3:
                    encontrou = True
                    id_orientacao = melhor_orientacao.id

                    print(f"\nConfiança da resposta: {confianca} ({melhor_pontos} pontos)")
                    melhor_orientacao.exibir()

                    # Exibe até duas alternativas caso existam
                    alternativas = [alt for pts, alt in resultados[1:3] if pts >= 3]
                    if alternativas:
                        print("\nOutras alternativas que podem ajudar:")
                        for alt in alternativas:
                            print(f" - [{alt.categoria}] {alt.titulo}")

                else:
                    print(f"\nConfiança da resposta: BAIXA ({melhor_pontos} pontos)")
                    print("Não encontrei uma resposta exata para sua dúvida.")
                    print("Sugestão: tente usar outras palavras-chave ou navegue pelas categorias.")
                    # Mostra categorias disponíveis para ajudar
                    print(f"Categorias disponíveis: {', '.join(self.base.categorias())}")
            else:
                print("\nNão encontrei nenhuma orientação na base de conhecimento.")

            # Pergunta se ajudou (s/n) com validação de entrada[cite: 4, 5]
            ajudou_str = ""
            while ajudou_str not in ["s", "n"]:
                ajudou_str = input("Essa orientação respondeu sua dúvida? (s/n): ").strip().lower()
                if ajudou_str not in ["s", "n"]:
                    print("Opção inválida. Digite apenas 's' para sim ou 'n' para não.")

            ajudou = True if ajudou_str == "s" else False

            # Calcula o tempo total do atendimento em segundos[cite: 5]
            tempo_gasto = round(time.time() - inicio, 1)

            # Registra no histórico do assistente[cite: 4, 5]
            registro = {
                "data": time.strftime("%Y-%m-%d %H:%M:%S"),
                "origem": "pergunta",
                "pergunta": pergunta,
                "id_orientacao": id_orientacao,
                "encontrou": encontrou,
                "ajudou": ajudou,
                "tentativas": tentativas,
                "tempo": tempo_gasto,
                "facilidade": None  # Será preenchido ao sair ou pode ser avaliado
            }
            self.historico.append(registro)
            self.salvar_historico_arquivo()
            break

    def navegar(self):
        """Permite navegar pelas categorias cadastradas e visualizar orientações"""
        categorias = self.base.categorias()
        if not categorias:
            print("[Aviso] Nenhuma categoria cadastrada na base.")
            return

        while True:
            print("\n--- Categorias Disponíveis ---")
            for i, cat in enumerate(categorias, 1):
                print(f"{i}. {cat}")
            print("0. Voltar ao menu principal")

            escolha = input("Escolha uma categoria (número): ").strip()
            if escolha == "0":
                return

            if escolha.isdigit() and 1 <= int(escolha) <= len(categorias):
                cat_escolhida = categorias[int(escolha) - 1]
                orientacoes_cat = self.base.por_categoria(cat_escolhida)

                while True:
                    print(f"\n--- Orientações da Categoria: {cat_escolhida} ---")
                    for i, o in enumerate(orientacoes_cat, 1):
                        print(f"{i}. {o.titulo}")
                    print("0. Voltar às categorias")

                    esc_ori = input("Escolha uma orientação (número): ").strip()
                    if esc_ori == "0":
                        break

                    if esc_ori.isdigit() and 1 <= int(esc_ori) <= len(orientacoes_cat):
                        inicio = time.time()
                        orientacao_obj = orientacoes_cat[int(esc_ori) - 1]
                        orientacao_obj.exibir()

                        ajudou_str = ""
                        while ajudou_str not in ["s", "n"]:
                            ajudou_str = input("\nEssa orientação respondeu sua dúvida? (s/n): ").strip().lower()
                            if ajudou_str not in ["s", "n"]:
                                print("Opção inválida. Digite 's' ou 'n'.")

                        ajudou = True if ajudou_str == "s" else False
                        tempo_gasto = round(time.time() - inicio, 1)

                        # Registra atendimento por navegação
                        registro = {
                            "data": time.strftime("%Y-%m-%d %H:%M:%S"),
                            "origem": "categoria",
                            "pergunta": f"Navegação: {cat_escolhida} -> {orientacao_obj.titulo}",
                            "id_orientacao": orientacao_obj.id,
                            "encontrou": True,
                            "ajudou": ajudou,
                            "tentativas": 1,
                            "tempo": tempo_gasto,
                            "facilidade": None
                        }
                        self.historico.append(registro)
                        self.salvar_historico_arquivo()
                    else:
                        print("Opção inválida. Tente novamente.")
            else:
                print("Opção inválida. Escolha um número da lista.")

    def indicadores(self):
        """Calcula e exibe os indicadores exigidos no projeto"""
        total_atendimentos = len(self.historico)
        if total_atendimentos == 0:
            print("\n[Indicadores] Nenhum atendimento registrado ainda.")
            return

        encontrados = sum(1 for h in self.historico if h["encontrou"])
        ajudaram = sum(1 for h in self.historico if h["ajudou"])

        # Resposta encontrada (%)[cite: 5]
        pct_encontrada = (encontrados / total_atendimentos) * 100

        # Taxa de acerto: ajudou (%)[cite: 5]
        pct_ajudou = (ajudaram / total_atendimentos) * 100

        # Tempo médio para encontrar[cite: 5]
        tempo_total = sum(h["tempo"] for h in self.historico)
        tempo_medio = tempo_total / total_atendimentos

        # Tentativas por atendimento[cite: 5]
        total_tentativas = sum(h["tentativas"] for h in self.historico)
        tentativas_media = total_tentativas / total_atendimentos

        # Facilidade de uso (1 a 5)[cite: 5]
        notas_facilidade = [h["facilidade"] for h in self.historico if h["facilidade"] is not None]
        media_facilidade = (sum(notas_facilidade) / len(notas_facilidade)) if notas_facilidade else "Não avaliado"

        # Lista de dúvidas sem solução[cite: 5]
        duvidas_sem_solucao = [h["pergunta"] for h in self.historico if not h["encontrou"] or not h["ajudou"]]

        print("\n" + "=" * 40)
        print(" INDICADORES DO ASSISTENTE")
        print("=" * 40)
        print(f"Total de atendimentos: {total_atendimentos}")
        print(f"Resposta encontrada: {pct_encontrada:.1f}%")
        print(f"Taxa de acerto (ajudou): {pct_ajudou:.1f}%")
        print(f"Tempo médio por atendimento: {tempo_medio:.1f} segundos")
        print(f"Tentativas médias por atendimento: {tentativas_media:.1f}")
        print(f"Facilidade de uso média: {media_facilidade}")
        print(f"Dúvidas sem solução registradas: {len(duvidas_sem_solucao)}")
        if duvidas_sem_solucao:
            print("  - Exemplos sem solução:")
            for d in duvidas_sem_solucao[:3]:  # Mostra até as 3 primeiras
                print(f"    * {d}")
        print("=" * 40)

    def exportar_csv(self):
        """Exporta os atendimentos para data/atendimentos.csv usando csv"""
        os.makedirs("data", exist_ok=True)
        campos = ["data", "origem", "pergunta", "id_orientacao", "encontrou", "ajudou", "tentativas", "tempo",
                  "facilidade"]

        try:
            with open(self.caminho_csv, "w", newline="", encoding="utf-8") as arquivo_csv:
                escritor = csv.DictWriter(arquivo_csv, fieldnames=campos)
                escritor.writeheader()
                for registro in self.historico:
                    escritor.writerow(registro)
            print(f"Atendimentos exportados com sucesso para '{self.caminho_csv}'.")
        except Exception as e:
            print(f"[Erro] Falha ao exportar para CSV: {e}")