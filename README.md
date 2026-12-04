Casa Sertaneja — Sistema de Gerenciamento de Cardápio e Pedidos

Projeto avaliativo desenvolvido para a disciplina de Coding (Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas — UNINASSAU João Pessoa), ministrada pelo professor Joseph Donald de Maceno Vieira.

1. Descrição do Software

O Casa Sertaneja é um sistema de gerenciamento de atendimento e cozinha executado 100% via terminal, desenvolvido em Python puro. A aplicação simula o fluxo operacional de um restaurante regional, permitindo que atendentes registrem pedidos rapidamente em diferentes modalidades de atendimento e que a administração controle o cardápio diário, acompanhe o status das comandas e visualize indicadores de vendas da sessão.

Toda a persistência de dados ocorre exclusivamente em memória principal (utilizando listas e dicionários nativos do Python), sem uso de arquivos externos ou bancos de dados, atendendo integralmente às restrições técnicas da avaliação.

2. Objetivos

Aplicar fundamentos de programação em Python: uso de estruturas de dados nativas (list e dict), estruturas condicionais, laços de repetição, tratamento e validação de entradas do usuário.

Praticar modularização e boas práticas: separação clara de responsabilidades entre módulos independentes e funções coesas.

Implementar operações CRUD completas: criação, consulta, atualização e exclusão aplicadas a duas entidades principais do domínio (Cardápio do Dia e Pedidos/Comandas).

Consolidar fluxo colaborativo com Git e GitHub: organização do desenvolvimento por meio de branches temáticas, commits semânticos e Pull Requests.

3. Funcionalidades Principais

3.1. Atendimento e Registro de Pedidos

Modalidades de atendimento: suporte a Comer Aqui (com número da mesa), Retirada (balcão) e Entrega (com endereço completo).

Montagem guiada do prato e bebidas (Regras de Negócio):

Proteínas: seleção de até 2 proteínas disponíveis no cardápio do dia.

Acompanhamentos: escolha de até 1 item por categoria (arroz, feijão, farofa, salada, etc.).

Bebidas: seleção única de até 1 suco e 1 refrigerante.

Observações: campo opcional para personalizações do cliente (ex.: "sem cebola", "carne bem passada").

Emissão e reimpressão de comanda: geração automática de número sequencial (#001, #002...), carimbo de data e hora (DD/MM/AAAA às HH:MM) via módulo nativo datetime e exibição formatada no terminal, além de atalho para reimpressão da última comanda.

3.2. Área Administrativa (Protegida por Senha)

Autenticação: acesso restrito mediante senha administrativa (12345) com controle de até 3 tentativas.

CRUD de Cardápio do Dia:

Listar itens cadastrados por categoria.

Adicionar novas proteínas, acompanhamentos ou bebidas.

Editar itens existentes.

Remover itens indisponíveis.

CRUD de Pedidos / Comandas:

Listar todos os pedidos registrados na sessão.

Consultar e reimprimir qualquer comanda pelo número.

Atualizar o status do pedido (Em preparo, Pronto, Entregue) ou sua observação.

Cancelar / excluir pedidos.

Resumo do Dia (Relatório): exibe o total de pedidos registrados, a distribuição por modalidade de atendimento e o ranking das proteínas mais pedidas.

3.3. Validação e Experiência no Terminal

Tratamento de entradas: funções dedicadas (ler_opcao_numerica e ler_texto_obrigatorio) impedem falhas por digitação inválida ou campos obrigatórios vazios.

Estilização nativa no terminal: módulo próprio (cores.py) utilizando sequências de escape ANSI (com ativação automática de modo VT no Windows) para destacar cabeçalhos, confirmações e alertas de erro sem dependências externas.

4. Organização do Projeto

O código foi estruturado de forma modular para facilitar a leitura, manutenção e apresentação:

ProjetoAv2/
├── main.py         # Ponto de entrada, menu principal e navegação da área administrativa
├── auth.py         # Validação de entradas, utilitários de tela e autenticação administrativa
├── cardapio.py     # Estrutura inicial do cardápio e operações CRUD do cardápio do dia
├── pedidos.py      # Fluxo de criação de pedidos, regras de negócio, CRUD de pedidos e resumo do dia
├── comanda.py      # Formatação e impressão visual das comandas no terminal
├── cores.py        # Paleta de cores ANSI nativas e suporte de compatibilidade no Windows
├── .gitignore      # Exclusão de arquivos temporários e cache do Python (__pycache__)
└── README.md       # Documentação completa do projeto



5. Como Executar o Sistema

Pré-requisitos

Python 3.8 ou superior instalado na máquina.

Nenhuma biblioteca externa é necessária (o sistema utiliza apenas a biblioteca padrão do Python).

Passo a passo

Clone o repositório para sua máquina local:

git clone https://github.com/PdroHenr/Sistema-Cardapio-AV2.git



Acesse a pasta do projeto:

cd Sistema-Cardapio-AV2



Execute o arquivo principal pelo terminal:

python main.py



(Opcional) Para acessar a Área Administrativa no menu principal (opção 5), utilize a senha padrão:

12345



6. Fluxo de Desenvolvimento com Git e GitHub

O versionamento do sistema seguiu boas práticas de engenharia de software:

Criação de branches específicas para cada funcionalidade ou correção (feat/auth-e-utilitarios, feat/cardapio-crud, feat/impressao-comanda, feat/pedidos-e-resumo, feat/menu-principal-e-integracao, fix/selecao-unica-bebidas, feat/data-hora-comanda, feat/cores-terminal).

Commits descritivos e atômicos acompanhando a evolução de cada módulo.

Abertura e revisão de Pull Requests (PRs) antes da integração (merge) na branch principal main.

7. Utilização de Inteligência Artificial no Desenvolvimento

Durante o desenvolvimento do sistema, ferramentas de Inteligência Artificial foram utilizadas como apoio técnico para arquitetura, refinamento de regras de negócio e acabamento visual, mantendo total compreensão e revisão manual de cada trecho integrado ao repositório.

Prompt 1 — Arquitetura Modular e CRUDs em Memória

Prompt utilizado:

"Preciso estruturar um sistema de restaurante em Python puro para rodar exclusivamente no terminal, usando apenas listas e dicionários em memória, sem arquivos ou banco de dados. Como dividir o projeto em módulos com CRUD completo para cardápio e pedidos, incluindo área administrativa protegida por senha e validações de entrada?"

Objetivo: Definir uma arquitetura limpa, separando responsabilidades entre módulos (main.py, auth.py, cardapio.py, pedidos.py e comanda.py) e garantindo que entradas inválidas não interrompessem a execução no terminal.

Resultado obtido: Criação da estrutura modular do sistema, implementação das funções de leitura segura (ler_opcao_numerica e ler_texto_obrigatorio), autenticação com limite de 3 tentativas e implementação dos dois CRUDs completos exigidos no escopo.

Prompt 2 — Refinamento da Regra de Negócio na Seleção de Bebidas e Data/Hora

Prompt utilizado:

"No fluxo de pedidos, quero que a escolha de sucos e refrigerantes permita selecionar apenas 1 unidade de cada por pedido, avançando automaticamente após a escolha ou ao digitar 0. Além disso, como adicionar automaticamente a data e a hora exatas na geração e impressão da comanda usando apenas recursos nativos do Python?"

Objetivo: Ajustar a regra de negócio de bebidas para evitar laços desnecessários no atendimento e enriquecer a comanda com o registro temporal exato do pedido sem bibliotecas externas.

Resultado obtido: Refatoração da função _escolher_bebidas em pedidos.py para seleção única direta e integração do módulo nativo datetime para gravar e exibir o campo Data/Hora alinhado no cabeçalho da comanda em comanda.py.

Prompt 3 — Estilização Visual no Terminal com Códigos ANSI Nativos

Prompt utilizado:

"Como adicionar cores aos menus, mensagens de confirmação, alertas de erro e cabeçalho da comanda no terminal usando apenas códigos ANSI nativos do Python, garantindo que funcione corretamente no Windows sem instalar bibliotecas externas?"

Objetivo: Melhorar a legibilidade e a experiência de uso no terminal mantendo a restrição de Python puro sem dependências de terceiros.

Resultado obtido: Criação do módulo cores.py com ativação automática do processamento de terminal virtual no Windows via ctypes e aplicação consistente de destaques visuais em auth.py, comanda.py, pedidos.py e main.py.

8. Autor

Pedro Henrique — Curso de Análise e Desenvolvimento de Sistemas (UNINASSAU João Pessoa)