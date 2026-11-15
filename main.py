# main.py
from base_conhecimento import BaseConhecimento
from assistente import Assistente
import os


def exibir_menu_principal():
    """Exibe o menu principal de interação com o cidadão."""
    print("\n" + "=" * 50)
    print("CITIZEN ASSIST AI - Assistente de Orientação ao Cidadão")
    print("=" * 50)
    print("1. Fazer uma pergunta (texto livre)")
    print("2. Navegar por categorias")
    print("3. Ver indicadores de atendimento (parciais)")
    print("0. Sair e encerrar atendimento")
    print("-" * 50)


def main():
    os.makedirs("data", exist_ok=True)

    caminho_json = "data/base_conhecimento.json"

    print("Carregando base de conhecimento...")
    # Inicializa e carrega a base de conhecimento a partir do JSON
    base = BaseConhecimento(caminho_json)
    base.carregar()

    # Inicializa o assistente digital com a base carregada
    assistente = Assistente("Citizen Assist AI", base)

    while True:
        exibir_menu_principal()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- Consulta por Texto Livre ---")
            assistente.perguntar()

        elif opcao == "2":
            print("\n--- Navegação por Categorias ---")
            assistente.navegar()

        elif opcao == "3":
            print("\n--- Indicadores Atuais de Atendimento ---")
            assistente.indicadores()

        elif opcao == "0":
            print("\nEncerrando o Citizen Assist AI...")

            # Pede a nota de facilidade de 1 a 5 antes de encerrar
            while True:
                try:
                    nota = int(input("De 1 a 5, qual foi a sua nota de facilidade de uso do assistente? "))
                    if 1 <= nota <= 5:
                        # Atribui a nota ao último atendimento ou salva no histórico geral
                        if assistente.historico:
                            assistente.historico[-1]["facilidade"] = nota
                        break
                    else:
                        print("Por favor, digite um valor entre 1 e 5.")
                except ValueError:
                    print("Entrada inválida. Digite um número inteiro de 1 a 5.")

            # Exporta os atendimentos para CSV e exibe os indicadores finais
            assistente.exportar_csv()
            print("\n--- Relatório Final de Indicadores ---")
            assistente.indicadores()
            print("\nObrigado por utilizar o Citizen Assist AI! Até logo.")
            break

        else:
            print("\n[Aviso] Opção inválida! Escolha uma opção entre 0 e 3.")


if __name__ == "__main__":
    main()