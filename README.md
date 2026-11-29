# Sistema de Cardápio Diário e Comandas — Casa Sertaneja

Projeto avaliativo da 2ª Avaliação da disciplina de **Coding** (UNINASSAU — Curso Tecnólogo em Análise e Desenvolvimento de Sistemas), desenvolvido em Python para execução exclusiva via terminal.

## Descrição e Objetivos

O sistema simula o fluxo de atendimento, montagem de pedidos e emissão de comandas da **Casa Sertaneja** diretamente pelo terminal. Ao iniciar, o sistema apresenta o **Menu Principal** para que o cliente ou a equipe escolha a operação desejada — exibindo as opções do cardápio apenas quando o usuário inicia um pedido (Comer aqui, Retirada ou Entrega).

Objetivos do projeto:
* Operar exclusivamente pelo terminal usando `input()` e `print()`, sem interfaces gráficas, frameworks web ou bancos de dados externos.
* Manter todos os dados (cardápio do dia e pedidos) armazenados em memória por meio de listas Python durante a execução do programa.
* Organizar o código em funções e módulos separados por responsabilidade, facilitando leitura, manutenção e apresentação pela equipe.
* Aplicar fluxo colaborativo no GitHub com branches, commits e Pull Requests, além de documentar o uso de IA.

## Fluxo de Funcionamento e Regras de Negócio

* **Menu Principal na inicialização:** ao executar o sistema, o usuário visualiza o menu principal com as opções de atendimento e gestão (sem exibir o cardápio logo na abertura):
  * `1` — Pedido para Comer Aqui
  * `2` — Pedido para Retirada
  * `3` — Pedido para Entrega
  * `4` — Gerenciar Cardápio do Dia *(acesso protegido por senha)*
  * `5` — Gerenciar Pedidos / Comandas *(acesso protegido por senha)*
  * `6` — Imprimir / Reimprimir Última Comanda
  * `7` — Resumo do Dia *(acesso protegido por senha)*
  * `0` — Sair do Sistema
* **Fluxo de pedido (opções 1, 2 e 3):** ao selecionar a modalidade desejada, o sistema solicita a identificação conforme o tipo de atendimento (nome e número da mesa para *Comer aqui*; nome para *Retirada*; nome e endereço para *Entrega*), exibe o cardápio do dia por etapas, permite escrever uma **observação** ao final e imprime a comanda formatada no terminal.
* **Regras de montagem do prato e bebidas:**
  * **Proteínas:** até **2 opções** escolhidas entre as opções disponíveis no dia (padrão de 5 opções).
  * **Acompanhamentos:** até **1 opção de cada categoria** (arroz, feijão, macarrão, salada e farofa — com até 4 opções diárias por categoria).
  * **Sucos e bebidas (fixos):** 5 opções de sucos (laranja, limão, maracujá, goiaba e abacaxi) e refrigerantes (Coca-Cola lata, KS e 1 litro).
* **Cardápio inicial em memória:** o sistema já inicia internamente com um cardápio diário preenchido nas listas em memória para facilitar testes e demonstrações, mantendo o CRUD completo disponível na área administrativa.
* **CRUD em memória (cardápio e pedidos):** cadastro, consulta, alteração e exclusão de itens do cardápio diário e de pedidos registrados na sessão.
* **Proteção administrativa por senha:** acesso às opções de gerenciamento e resumo protegido pela senha `12345`.
* **Resumo do dia:** exibição rápida do total de pedidos registrados na memória, divisão por modalidade (*Comer aqui*, *Retirada* e *Entrega*) e proteínas mais pedidas.
* **Validação de entradas:** tratamento de entradas inválidas no terminal para evitar falhas durante a navegação.

## Organização do Projeto

```text
casa-sertaneja-comandas/
├── main.py              # Menu principal, fluxo de navegação e ponto de entrada no terminal
├── cardapio.py          # Listas iniciais em memória e CRUD do cardápio do dia
├── pedidos.py           # Fluxo de pedido, regras de seleção, CRUD de pedidos e resumo do dia
├── comanda.py           # Formatação e impressão da comanda no terminal
├── auth.py              # Validação da senha administrativa (12345) e utilitários de entrada
└── README.md            # Documentação do projeto
```

## Instruções de Execução

1. Certifique-se de ter o **Python 3** instalado no computador.
2. Clone o repositório e acesse a pasta do projeto no terminal ou no VS Code:

```bash
git clone <URL_DO_REPOSITORIO>
cd casa-sertaneja-comandas
```

3. Execute o programa principal pelo terminal:

```bash
python