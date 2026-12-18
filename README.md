# 🔐 Ransomware Simulado com Python

Projeto prático de cibersegurança desenvolvido para fins educacionais. A atividade demonstra, em um laboratório local e controlado, o funcionamento básico de criptografia e descriptografia de arquivos usando Python e a biblioteca `cryptography` (Fernet).

> ⚠️ **Aviso de segurança**  
> Este repositório documenta uma simulação didática. Execute os scripts somente em uma pasta de testes com arquivos descartáveis e de sua propriedade. Não utilize documentos reais, pastas pessoais, unidades compartilhadas ou sistemas de terceiros. Não publique chaves, senhas ou arquivos sensíveis. O código não deve ser usado para causar indisponibilidade ou exigir pagamentos.

---

## 📚 Sumário

- [1. Objetivo do projeto](#1-objetivo-do-projeto)
- [2. Ambiente e ferramentas](#2-ambiente-e-ferramentas)
- [3. Estrutura do projeto](#3-estrutura-do-projeto)
- [4. Etapa 01 — Criptografia](#4-etapa-01--criptografia)
- [5. Etapa 02 — Descriptografia](#5-etapa-02--descriptografia)
- [6. Resultado observado](#6-resultado-observado)
- [7. Dificuldade encontrada: InvalidToken](#7-dificuldade-encontrada-invalidtoken)
- [8. Medidas de prevenção e defesa](#8-medidas-de-prevenção-e-defesa)
- [9. Limitações e pontos de atenção do exercício](#9-limitações-e-pontos-de-atenção-do-exercício)
- [10. Conclusão e aprendizados](#10-conclusão-e-aprendizados)

---

## 1. Objetivo do projeto

O objetivo foi compreender, de forma prática, como um ransomware pode tornar arquivos indisponíveis por meio da criptografia e por que a chave correta é essencial para a recuperação.

A atividade foi dividida em duas etapas:

1. **Criptografia:** geração e armazenamento de uma chave, leitura dos arquivos que estão na pasta de laboratório e gravação do conteúdo criptografado.
2. **Descriptografia:** leitura da mesma chave, recuperação do conteúdo original e confirmação da restauração pelo terminal.

A mensagem de resgate foi criada apenas para representar, em caráter demonstrativo, o tipo de mensagem associado a esse cenário. O endereço indicado no código é fictício (`XYZ`); não existe operação de pagamento neste projeto.

## 2. Ambiente e ferramentas

| Item | Descrição |
|---|---|
| Linguagem | Python |
| Biblioteca externa | `cryptography` |
| Recurso de criptografia | `cryptography.fernet.Fernet` |
| Biblioteca padrão | `os` — navegação na pasta de testes |
| Editor mostrado nas capturas | Visual Studio Code |
| Escopo dos arquivos | Pasta local `test_files/` |

### Instalação da dependência

Com o Python instalado, instale a biblioteca utilizada pelo projeto:

```bash
pip install -r requirements.txt
```

### Execução no laboratório local

1. Coloque somente arquivos fictícios e descartáveis em `test_files/`.
2. Execute a etapa de criptografia uma única vez:

```bash
python ransoware.py
```

3. Sem executar novamente a etapa anterior, recupere os arquivos com a mesma chave:

```bash
python descriptografar.py
```

No PowerShell do Windows, os comandos também podem ser escritos como `python .\ransoware.py` e `python .\descriptografar.py`. A execução altera o conteúdo dos arquivos da pasta `test_files/`; faça isso somente com cópias descartáveis. O script de criptografia gera uma nova chave sempre que é iniciado e substitui a chave anterior.

## 3. Estrutura do projeto

```text
ransomware-simulado/
├── imagens/
│   ├── criptografia/       # Registros 01 a 12
│   └── descriptografia/    # Registros 01 a 08
├── test_files/             # Pasta local para arquivos fictícios
├── ransoware.py            # Script da etapa de criptografia
├── descriptografar.py      # Script da etapa de recuperação
├── requirements.txt        # Dependência Python
├── .gitignore              # Impede o envio de chaves e arquivos locais
└── README.md
```

**Importante:** `chave.key`, `LEIA ISSO.txt` e o conteúdo local de `test_files/` não devem ser enviados ao GitHub. O arquivo `.gitignore` já contém regras para evitar esse envio. A pasta `test_files/` deve receber somente arquivos fictícios e descartáveis durante a execução local.

---

## 4. Etapa 01 — Criptografia

Nesta etapa, o script `ransoware.py` utiliza a biblioteca Fernet para gerar uma chave e criptografar os arquivos encontrados dentro de `test_files/`.

### 4.1. Preparação do ambiente

A primeira captura mostra a pasta do projeto e os arquivos de teste utilizados durante a atividade.

![Registro 01 — Ambiente de teste](imagens/criptografia/01-ambiente-de-testes.png)

### 4.2. Importação das bibliotecas

O código importa `Fernet`, responsável pelas operações criptográficas, e `os`, utilizado para percorrer o diretório de testes.

![Registro 02 — Bibliotecas utilizadas](imagens/criptografia/02-bibliotecas-utilizadas.png)

### 4.3. Geração da chave

A função `gerar_chave()` chama `Fernet.generate_key()` e grava o resultado no arquivo local `chave.key`. Essa chave será necessária na etapa de descriptografia.

![Registro 03 — Geração da chave](imagens/criptografia/03-geracao-da-chave.png)

### 4.4. Carregamento da chave

A função `carregar_chave()` abre o arquivo em modo binário (`rb`) e lê a chave armazenada.

![Registro 04 — Carregamento da chave](imagens/criptografia/04-carregamento-da-chave.png)

### 4.5. Função de criptografia

A função `criptografar_arquivo()` lê os bytes do arquivo, aplica `fernet.encrypt()` e grava o resultado no mesmo caminho. Com isso, o conteúdo original deixa de ficar legível até que seja descriptografado com a chave correspondente.

![Registro 05 — Função de criptografia](imagens/criptografia/05-funcao-de-criptografia.png)

### 4.6. Localização dos arquivos

A função `encontrar_arquivos()` percorre a pasta indicada com `os.walk()` e monta uma lista dos caminhos encontrados. Na execução documentada, o diretório informado foi `test_files`.

![Registro 06 — Localização dos arquivos](imagens/criptografia/06-localizacao-dos-arquivos.png)

### 4.7. Mensagem demonstrativa

A função `criar_mensagem_resgate()` cria o arquivo `LEIA ISSO.txt` com um texto demonstrativo. A mensagem faz parte da simulação acadêmica e não representa uma cobrança real.

![Registro 07 — Mensagem demonstrativa](imagens/criptografia/07-mensagem-simulada.png)

### 4.8. Execução principal

A função `main()` reúne as etapas: gera a chave, carrega a chave, localiza os arquivos de teste, chama a função de criptografia para cada arquivo e cria a mensagem demonstrativa.

![Registro 08 — Execução principal](imagens/criptografia/08-execucao-principal.png)

### 4.9. Resultado do arquivo criptografado

A captura apresenta o conteúdo do arquivo após a aplicação da criptografia. O texto original deixa de ser diretamente legível.

![Registro 09 — Arquivo criptografado](imagens/criptografia/09-arquivo-criptografado.png)

### 4.10. Chave gerada

A captura registra a criação do arquivo `chave.key`. O valor da chave foi ocultado na imagem publicada para evitar a exposição de material criptográfico.

![Registro 10 — Chave ocultada](imagens/criptografia/10-chave-gerada-ocultada.png)

### 4.11. Mensagem gerada

Após a execução, o arquivo `LEIA ISSO.txt` aparece no ambiente. A captura registra o resultado da função de criação da mensagem.

![Registro 11 — Mensagem gerada](imagens/criptografia/11-mensagem-gerada.png)

### 4.12. Confirmação no terminal

O terminal registra a mensagem de conclusão apresentada pelo script ao terminar a etapa de criptografia.

![Registro 12 — Execução no terminal](imagens/criptografia/12-resultado-no-terminal.png)

---

## 5. Etapa 02 — Descriptografia

A segunda etapa utiliza o script `descriptografar.py`. O processo lê a chave armazenada em `chave.key`, localiza os arquivos dentro de `test_files/` e tenta recuperar o conteúdo original.

### 5.1. Importação das bibliotecas

Assim como na primeira etapa, são importados `Fernet` e `os`.

![Registro 01 — Importação das bibliotecas](imagens/descriptografia/01-importacao-das-bibliotecas.png)

### 5.2. Carregamento da mesma chave

A função `carregar_chave()` lê o arquivo `chave.key` em modo binário. É essencial utilizar a mesma chave que foi usada para criptografar os arquivos.

![Registro 02 — Carregamento da chave](imagens/descriptografia/02-carregamento-da-chave.png)

### 5.3. Função de descriptografia

A função `descriptografar_arquivo()` lê o conteúdo criptografado, chama `f.decrypt(dados)` e grava os bytes recuperados no arquivo.

![Registro 03 — Função de descriptografia](imagens/descriptografia/03-funcao-de-descriptografia.png)

### 5.4. Localização dos arquivos

A função `encontrar_arquivos()` percorre o diretório `test_files` e monta a lista utilizada pela rotina de recuperação.

![Registro 04 — Localização dos arquivos](imagens/descriptografia/04-localizacao-dos-arquivos.png)

### 5.5. Execução principal

A função `main()` carrega a chave, percorre os arquivos encontrados e chama `descriptografar_arquivo()` para cada item. O terminal recebe uma mensagem para cada arquivo processado.

![Registro 05 — Execução principal](imagens/descriptografia/05-execucao-principal.png)

### 5.6. Confirmação da execução

A captura mostra o retorno do terminal após a execução do script de descriptografia.

![Registro 06 — Confirmação da execução](imagens/descriptografia/06-confirmacao-da-execucao.png)

### 5.7. Recuperação do arquivo `senhas.txt`

O registro mostra que o arquivo voltou a exibir conteúdo legível. O conteúdo da linha foi ocultado na cópia publicada porque a captura original continha uma senha.

![Registro 07 — Arquivo de senhas restaurado, conteúdo ocultado](imagens/descriptografia/07-arquivo-senhas-restaurado-ocultado.png)

### 5.8. Recuperação do arquivo `dados_confidenciais.txt`

A captura documenta a recuperação do segundo arquivo. Nome e número de documento foram ocultados para proteger os dados pessoais presentes na imagem original.

![Registro 08 — Arquivo de dados restaurado, informações pessoais ocultadas](imagens/descriptografia/08-arquivo-de-dados-restaurado-ocultado.png)

---

## 6. Resultado observado

De acordo com as capturas da atividade:

| Etapa | Resultado documentado |
|---|---|
| Criptografia | O terminal informou que os arquivos foram criptografados. |
| Mensagem demonstrativa | O arquivo `LEIA ISSO.txt` foi gerado. |
| Descriptografia | O terminal informou a recuperação de `dados_confidenciais.txt` e `senhas.txt`. |
| Conferência | As capturas mostram os arquivos novamente legíveis; os dados sensíveis foram ocultados na versão pública. |

A atividade demonstra o ciclo de criptografia e recuperação com uma chave simétrica compartilhada entre as duas etapas.

## 7. Dificuldade encontrada: InvalidToken

Em uma das capturas da etapa de recuperação aparece a exceção `cryptography.fernet.InvalidToken`. A documentação da biblioteca explica que essa exceção ocorre quando o token fornecido é inválido — por exemplo, quando está malformado ou não possui uma assinatura válida. A captura, sozinha, não permite determinar a causa exata do erro ocorrido durante aquela tentativa.

Na sequência registrada, houve uma nova execução do script de criptografia e, depois, o terminal mostrou mensagens de descriptografia para os dois arquivos. Essa experiência reforçou a importância de manter a chave correspondente ao conteúdo criptografado.

**Ponto crítico do código desenvolvido:** a função `main()` de `ransoware.py` chama `gerar_chave()` sempre que o script é iniciado. Isso sobrescreve a chave anterior. Portanto, executar o script novamente depois de criptografar arquivos pode tornar impossível recuperar os arquivos que foram cifrados com a chave anterior. Em um laboratório, preserve uma cópia segura da chave e não repita a etapa de criptografia sobre arquivos já criptografados.

Referência técnica: [Documentação oficial do Fernet — Cryptography](https://cryptography.io/en/stable/fernet/).

---

## 8. Medidas de prevenção e defesa

O exercício ajuda a compreender por que medidas preventivas são importantes para reduzir os impactos de ransomware em ambientes reais.

1. **Backups regulares e isolados:** manter cópias atualizadas, protegidas contra alteração por usuários e processos comuns, e testar periodicamente a restauração.
2. **Princípio do menor privilégio:** limitar as permissões de gravação e acesso de cada usuário e aplicação ao mínimo necessário.
3. **Antivírus e EDR:** utilizar soluções de proteção atualizadas e monitorar comportamentos incomuns, como alterações em massa de arquivos.
4. **Firewall e segmentação de rede:** reduzir conexões desnecessárias e limitar a propagação entre equipamentos e segmentos.
5. **Atualizações:** manter sistema operacional, navegadores e aplicações corrigidos.
6. **Proteção de credenciais e chaves:** não armazenar chaves junto aos dados criptografados, não publicá-las em repositórios e controlar rigorosamente o acesso.
7. **Sandbox e laboratório isolado:** analisar arquivos suspeitos em ambientes separados, descartáveis e sem acesso a dados de produção.
8. **Conscientização dos usuários:** orientar sobre anexos, links, downloads e solicitações suspeitas.
9. **Plano de resposta a incidentes:** definir procedimentos para isolar equipamentos, preservar evidências, acionar responsáveis e recuperar dados a partir de backups confiáveis.

## 9. Limitações e pontos de atenção do exercício

- A atividade é uma demonstração local e não reproduz todos os comportamentos de um ransomware real.
- Os scripts percorrem os arquivos encontrados no diretório `test_files` indicado no código; por isso, essa pasta deve conter exclusivamente arquivos descartáveis e não deve ser usada para armazenar documentos pessoais.
- A chave é salva localmente em `chave.key`. A perda ou substituição dessa chave impede a recuperação dos arquivos criptografados com ela.
- A geração de uma nova chave a cada execução de `ransoware.py` é uma limitação importante identificada no código.
- As capturas originais continham dados pessoais, senha e valor de chave. Esses trechos foram ocultados nas imagens deste repositório.
- Para qualquer repetição do exercício, use arquivos fictícios recém-criados, restaure-os antes de iniciar outro ciclo e mantenha uma cópia de segurança independente.
- O arquivo `.gitignore` ajuda a evitar o envio da chave e dos arquivos locais, mas sempre confira a lista de arquivos antes de fazer `git push`; regras de ignore não removem arquivos que já tenham sido adicionados ao histórico.

## 10. Conclusão e aprendizados

O desafio permitiu acompanhar, na prática, as duas operações de uma criptografia simétrica aplicada a arquivos: transformar o conteúdo original em dados não legíveis e recuperá-lo utilizando a chave correspondente.

Também foi possível observar a importância do gerenciamento de chaves, identificar a exceção `InvalidToken`, reconhecer os riscos de executar novamente uma rotina que gera uma nova chave e relacionar o cenário a medidas de prevenção, detecção e recuperação.

Mais do que reproduzir uma técnica, o principal aprendizado foi compreender como a proteção de dados depende de controles em camadas: backups confiáveis, privilégios mínimos, monitoramento, atualização, conscientização e um processo de resposta a incidentes.

**Projeto desenvolvido para fins educacionais e de conscientização em cibersegurança.**
