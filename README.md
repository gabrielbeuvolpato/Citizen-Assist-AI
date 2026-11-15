# Citizen-Assist-AI


Citizen Assist AI — Assistente Digital de Orientação ao Cidadão

Projeto desenvolvido para a Global Solution 2026.2 (Desafio CitizenTech) na disciplina de Pensamento Computacional e Automação com Python — FIAP.

Integrantes da Equipe

Nome Completo: Gabriel Beu Volpato— RM: 563008

 Público-Alvo e Problema Escolhido

Público-alvo: Cidadãos em busca de acesso simplificado a serviços públicos essenciais (com foco em saúde pública, documentação civil e direitos trabalhistas).

Problema resolvido: Muitas pessoas perdem tempo ou caem em páginas não oficiais ao tentar descobrir onde emitir documentos básicos, quais comprovantes levar para atendimentos no SUS ou como solicitar benefícios trabalhistas. O Citizen Assist AI centraliza essas informações em linguagem simples, validada em fontes oficiais, exibindo sempre a data de verificação e bloqueando o envio de dados pessoais sensíveis.

 Objetivos de Desenvolvimento Sustentável (ODS) Relacionados

Redução das Desigualdades: Democratiza o acesso à informação pública em linguagem clara e acessível, reduzindo barreiras burocráticas para a população.

Paz, Justiça e Instituições Eficazes: Promove instituições transparentes e acesso público à informação confiável, combatendo a desinformação e sites fraudulentos.


Estrutura de Arquivos

citizen-assist-ai/
├── README.md
├── main.py                  # Ponto de entrada e menu interativo no terminal
├── orientacao.py            # Classe Orientacao (representação e exibição de cada registro)
├── base_conhecimento.py     # Classe BaseConhecimento (leitura do JSON, normalização e busca)
├── assistente.py            # Classe Assistente (atendimento, validação LGPD, histórico e CSV)
└── data/
    ├── base_conhecimento.json   # Base verificada com orientações oficiais
    ├── historico.json           # Registro automático de todos os atendimentos
    └── atendimentos.csv         # Relatório exportado ao encerrar o sistema


Regra de Pontuação e Níveis de Confiança

Antes da comparação, tanto a pergunta do cidadão quanto as palavras-chave e títulos passam pela função normalizar(), que converte o texto para minúsculas, remove acentos e elimina pontuações.

Critérios de Pontuação (pontuar())

+3 pontos: Para cada palavra_chave cadastrada na orientação que aparece na pergunta do usuário.

+1 ponto: Para cada palavra da pergunta (com 4 letras ou mais) que aparece no titulo da orientação.

Classificação de Confiança

Confiança ALTA: 6 pontos ou mais

Confiança MÉDIA: 3 a 5 pontos

Não encontrada: Menos de 3 pontos (o assistente informa que não encontrou resposta exata e sugere navegar pelas categorias disponíveis).


Fontes Oficiais Consultadas

Todas as orientações presentes em data/base_conhecimento.json foram extraídas e verificadas nos seguintes portais governamentais e oficiais:

Ministério da Saúde (Cartão SUS, Vacinação e Farmácia Popular): https://www.gov.br/saude

Ministério da Justiça e Segurança Pública (Carteira de Identidade Nacional - CIN): https://www.gov.br/mj

Receita Federal do Brasil (CPF): https://www.gov.br/receitafederal

Tribunal Superior Eleitoral (Título de Eleitor): https://www.tse.jus.br

Ministério do Trabalho e Emprego (CTPS Digital e Seguro-Desemprego): https://www.gov.br/trabalho

Caixa Econômica Federal (FGTS): https://www.caixa.gov.br

Polícia Federal (Passaporte): https://www.gov.br/pf


Limitações e Privacidade

Canal não oficial: O assistente é uma ferramenta educacional de triagem e orientação; ele sempre exibe o aviso explícito de que não substitui os canais oficiais do governo.

Proteção de Dados Pessoais: O sistema nunca solicita nome, CPF, telefone ou e-mail. Entradas contendo @ ou sequências de 8 ou mais dígitos são bloqueadas automaticamente e descartadas sem gravação no histórico.

Limitação técnica da busca: Como o motor de busca opera estritamente por correspondência léxica e palavras-chave pré-cadastradas no JSON (sem processamento de linguagem natural generativo), perguntas com erros graves de ortografia ou sinônimos não mapeados podem não atingir a pontuação mínima de confiança.

🎥 Vídeo Técnico de Demonstração

Link no YouTube (Não Listado): [Inserir o link do vídeo técnico aqui]
