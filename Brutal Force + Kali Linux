# 🔐 Simulação de Ataque de Força Bruta com Medusa e Kali Linux

Documentação de um desafio prático de cibersegurança realizado em **ambiente virtual e controlado**, como parte dos estudos da formação *Cibersegurança do Zero*, da DIO.

O objetivo foi compreender como tentativas repetidas de autenticação podem expor serviços com credenciais fracas e estudar medidas de prevenção e mitigação.

> ⚠️ **Aviso de segurança:** todos os testes descritos neste documento foram realizados em máquinas virtuais próprias, conectadas por uma rede isolada (*Host-Only*) no VirtualBox. As técnicas não devem ser utilizadas contra sistemas, contas ou redes de terceiros sem autorização expressa.

---

## 📚 Sumário

- [1. Ambiente e ferramentas](#1-ambiente-e-ferramentas)
- [2. Preparação do laboratório](#2-preparação-do-laboratório)
- [3. Reconhecimento e mapeamento](#3-reconhecimento-e-mapeamento)
- [4. Cenário 1 — Serviço FTP](#4-cenário-1--serviço-ftp)
- [5. Cenário 2 — Formulário DVWA](#5-cenário-2--formulário-dvwa)
- [6. Cenário 3 — Serviço SMB](#6-cenário-3--serviço-smb)
- [7. Resultados e aprendizados](#7-resultados-e-aprendizados)
- [8. Medidas de mitigação e defesa](#8-medidas-de-mitigação-e-defesa)

---

## 1. Ambiente e ferramentas

| Item | Descrição |
|---|---|
| Virtualizador | Oracle VirtualBox |
| Configuração de rede | Host-Only (rede isolada) |
| Máquina atacante | Kali Linux |
| Máquina de laboratório/alvo | Metasploitable 2 |
| Aplicação web vulnerável | DVWA (Damn Vulnerable Web Application) |
| Ferramentas | Nmap, Medusa e Enum4linux, conforme as etapas documentadas |

### Objetivo do laboratório

- Identificar máquinas e serviços ativos na rede isolada.
- Reconhecer serviços e versões por meio do Nmap.
- Entender como listas de usuários e senhas (*wordlists*) são utilizadas em testes de autenticação.
- Observar respostas de autenticação em serviços FTP, aplicações web e SMB.
- Relacionar os resultados com medidas de defesa.

---

## 2. Preparação do laboratório

### 2.1. Identificação do endereço IP no Metasploitable 2

Após iniciar a máquina Metasploitable 2 e realizar o login no ambiente de laboratório, utilize o comando abaixo para consultar as interfaces de rede e identificar o endereço IP:

```bash
ip a
```

**Credenciais padrão do laboratório:**

- Usuário: `msfadmin`
- Senha: `msfadmin`

> Essas credenciais são específicas da máquina vulnerável utilizada no exercício. Não devem ser reutilizadas em sistemas reais.

![Terminal do Metasploitable 2 com a identificação do endereço IP](https://github.com/user-attachments/assets/3f02899d-1aeb-4457-b00a-61ac13893d2a)

---

## 3. Reconhecimento e mapeamento

Antes dos testes de autenticação, foi realizado o reconhecimento dos serviços disponíveis na máquina de laboratório.

```bash
nmap -sV <IP_DO_ALVO>
```

O parâmetro `-sV` solicita a identificação dos serviços e de suas versões. O resultado permite observar quais portas estão abertas e quais serviços foram identificados.

Entre os serviços observados durante a atividade estavam:

- **FTP** — associado normalmente à porta 21.
- **SSH** — associado normalmente à porta 22.
- **Telnet** — associado normalmente à porta 23.
- **SMTP** — associado normalmente à porta 25.

Também foram identificadas versões de serviços, como VSFTPD 2.3.4 e OpenSSH 4.7p1, conforme a saída apresentada na captura.

> A identificação de uma versão antiga é um indício que merece investigação, mas, isoladamente, não confirma que o serviço esteja vulnerável.

![Resultado do Nmap com portas, serviços e versões identificados](https://github.com/user-attachments/assets/a019ccaf-67db-4756-b512-90e76b4ffa67)

---

## 4. Cenário 1 — Serviço FTP

O primeiro cenário teve como foco o serviço FTP. O objetivo foi observar o processo de autenticação em um serviço disponível na máquina de laboratório.

### 4.1. Criação das wordlists

Foram criados dois arquivos de teste: um contendo nomes de usuários e outro contendo senhas. O comando `printf` foi utilizado para gravar cada valor em uma linha.

**Lista de usuários — `users.txt`:**

```bash
printf '%s\n' 'user' 'msfadmin' 'admin' 'root' > users.txt
```

**Lista de senhas — `pass.txt`:**

```bash
printf '%s\n' '123456' 'password' 'qwerty' 'msfadmin' > pass.txt
```

Essas listas foram criadas exclusivamente para o exercício, com poucas entradas e valores de teste.

![Criação das wordlists de usuários e senhas no Kali Linux](https://github.com/user-attachments/assets/95b70c79-4b56-4f67-9808-8ed9360e7e8a)

### 4.2. Verificação do serviço

Para verificar a resposta do serviço FTP no endereço do laboratório, foi utilizado:

```bash
ftp <IP_DO_ALVO>
```

![Verificação da disponibilidade do serviço FTP](https://github.com/user-attachments/assets/48e50729-045a-48ba-ad4a-d88fe6490545)

### 4.3. Teste controlado com Medusa

A Medusa foi utilizada para testar a autenticação no serviço FTP com as listas preparadas para o laboratório.

```bash
medusa -h <IP_DO_ALVO> -U users.txt -P pass.txt -M ftp
```

**Significado dos principais parâmetros:**

| Parâmetro | Função |
|---|---|
| `-h` | Define o host de destino do teste. |
| `-U` | Informa o arquivo que contém a lista de usuários. |
| `-u` | Informa um único nome de usuário. |
| `-P` | Informa o arquivo que contém a lista de senhas. |
| `-p` | Informa uma única senha. |
| `-M` | Define o módulo do serviço que será testado, neste cenário `ftp`. |

A captura abaixo registra a execução da ferramenta e o retorno observado durante a atividade.

![Execução da Medusa no cenário FTP](https://github.com/user-attachments/assets/86057187-a5ae-48ba-ad4a-d88fe6490545)

---

## 5. Cenário 2 — Formulário DVWA

Neste cenário, o teste foi realizado em um formulário de autenticação da **DVWA**, uma aplicação intencionalmente vulnerável utilizada para estudos de segurança em laboratório.

### 5.1. Preparação das wordlists

Foram utilizadas listas de usuários e senhas criadas para o exercício:

```bash
printf '%s\n' 'user' 'msfadmin' 'admin' 'root' > users.txt
printf '%s\n' '123456' 'password' 'qwerty' 'msfadmin' > pass.txt
```

![Preparação das wordlists para o cenário DVWA](https://github.com/user-attachments/assets/0867d7a6-acfc-450e-87e4-ab08dd7f6589)

### 5.2. Acesso à página de login

Com o endereço IP identificado na rede isolada, a página de login da DVWA foi acessada pelo navegador:

```text
http://<IP_DO_ALVO>/dvwa/login.php
```

![Página de autenticação da DVWA](https://github.com/user-attachments/assets/dbe41a5b-a69d-4655-b406-e8eeb0bd7ab2)

### 5.3. Inspeção das ferramentas do desenvolvedor

As ferramentas de desenvolvedor do navegador foram abertas para observar a comunicação entre o formulário e a aplicação.

![Ferramentas de desenvolvedor do navegador](https://github.com/user-attachments/assets/94a38b39-8712-48eb-aa65-b8e4df07ad0a)

### 5.4. Análise da requisição na aba Network

Na aba **Network/Rede**, foi realizada uma tentativa manual de login para localizar a requisição enviada pelo formulário.

Essa análise permite observar, em contexto, informações como o método HTTP, o endereço solicitado, os campos enviados e a resposta retornada pela aplicação.

![Análise da requisição do formulário na aba Network](https://github.com/user-attachments/assets/246e4540-edea-41c2-8cfd-1337852f9eb9)

### 5.5. Observação dos dados enviados

A requisição foi examinada para compreender como o formulário transmite os dados e como a aplicação diferencia uma autenticação válida de uma tentativa inválida.

**Atenção:** antes de publicar capturas, oculte senhas, cookies, tokens de sessão, identificadores e quaisquer outros dados que possam permitir o acesso à aplicação.

![Detalhes da requisição do formulário](https://github.com/user-attachments/assets/21868c00-234c-4b92-afe9-499811fbe65e)

### 5.6. Teste documentado com Medusa

A execução no cenário web depende dos parâmetros específicos do módulo utilizado e da estrutura do formulário. Por isso, o comando abaixo é apresentado como **modelo de referência**, e não como uma linha pronta para ser executada sem adaptação:

```bash
medusa -h <IP_DO_ALVO> -U users.txt -P pass.txt -M <MODULO_HTTP> -t 6
```

Os parâmetros específicos da página, dos campos do formulário e da mensagem de falha devem ser documentados de acordo com a configuração observada no laboratório e com a ajuda da versão do módulo instalada.

![Execução da Medusa no cenário DVWA](https://github.com/user-attachments/assets/dc6e1a3f-705c-435c-af47-e00b1a142e20)

### 5.7. Verificação do resultado

Após a execução, o retorno da ferramenta foi analisado para verificar se houve identificação de uma combinação de autenticação válida.

![Retorno observado na execução da Medusa no cenário DVWA](https://github.com/user-attachments/assets/8514fed1-e432-489f-96eb-9196e0db0487)

Em seguida, foi realizado o acesso ao formulário para confirmar o resultado no ambiente de laboratório.

![Formulário DVWA acessado após o teste](https://github.com/user-attachments/assets/cc46fe5b-f539-455d-bcf2-1b389cb8b6f0)

---

## 6. Cenário 3 — Serviço SMB

O terceiro cenário teve como foco o serviço SMB. A atividade envolveu a preparação das listas, a enumeração de informações disponíveis no ambiente e a observação de uma técnica de *password spraying*.

### 6.1. Preparação das wordlists

Foram utilizadas listas de usuários e senhas preparadas para o laboratório.

![Wordlists utilizadas no cenário SMB](https://github.com/user-attachments/assets/b2992af3-cd0d-4d3b-9201-5689e50137b0)

### 6.2. Enumeração de informações

Foi realizada uma etapa de enumeração com a ferramenta Enum4linux para observar informações disponibilizadas pelo serviço SMB no ambiente de teste.

![Enumeração de informações do SMB com Enum4linux](https://github.com/user-attachments/assets/e627d44d-ee9f-41fa-8825-6a891cb42e25)

### 6.3. Teste de autenticação

Também foi observada a técnica de **password spraying**, que consiste em testar uma senha por vez contra diferentes usuários. Em ambientes reais, essa prática pode ser difícil de perceber quando não há monitoramento e limitação adequada de tentativas.

No laboratório, a Medusa foi utilizada para observar o comportamento do serviço e os retornos de autenticação.

![Execução do teste de password spraying no cenário SMB](https://github.com/user-attachments/assets/309045d8-50a8-484d-8687-3a1f3acf3ff1)

### 6.4. Análise do retorno

O retorno foi verificado para identificar se o serviço indicou uma autenticação válida e quais informações poderiam ser confirmadas no ambiente de teste.

> Uma autenticação válida não significa, por si só, que a conta tenha privilégios administrativos. A permissão precisa ser verificada separadamente.

![Análise do resultado no cenário SMB](https://github.com/user-attachments/assets/88838f4e-e739-460c-955f-99ef9625c00e)

---

## 7. Resultados e aprendizados

Durante a atividade, foi possível acompanhar o reconhecimento de serviços com o Nmap e observar como a Medusa se comporta ao testar credenciais em diferentes serviços de laboratório.

| Cenário | O que foi observado |
|---|---|
| FTP | A execução registrou um retorno positivo de autenticação, conforme a captura do exercício. |
| DVWA | O retorno da ferramenta foi conferido com o acesso ao formulário da aplicação. |
| SMB | Foram realizadas enumeração e observação de tentativas por password spraying; o nível de acesso deve ser confirmado separadamente. |

**Principais aprendizados:**

- Serviços expostos precisam ser inventariados e mantidos atualizados.
- Senhas fracas ou reutilizadas aumentam o risco de acesso indevido.
- Mensagens de erro e respostas de autenticação podem fornecer pistas sobre o comportamento de uma aplicação.
- Monitoramento, limitação de tentativas e autenticação multifator ajudam a reduzir o risco.

*Observação: não foram informados tempos de execução ou quantidades totais de tentativas; por isso, esses dados não foram estimados.*

---

## 8. Medidas de mitigação e defesa

Para reduzir o risco de ataques de força bruta e password spraying em sistemas reais, recomenda-se:

1. **Política de senhas fortes e exclusivas:** evitar senhas padrão, curtas ou presentes em listas comuns. Não reutilizar a mesma senha em diferentes serviços.
2. **Autenticação multifator (MFA):** adicionar uma segunda etapa de verificação, reduzindo o impacto de uma senha descoberta.
3. **Limitação de tentativas:** aplicar atrasos progressivos, limites de tentativas e bloqueios temporários com cuidado para evitar que o mecanismo seja usado para provocar indisponibilidade.
4. **Monitoramento e alertas:** registrar falhas de autenticação e identificar padrões incomuns, como muitas tentativas distribuídas entre várias contas.
5. **Ferramentas de proteção:** utilizar soluções adequadas ao serviço, como Fail2ban, para analisar registros e bloquear origens com comportamento suspeito.
6. **Atualização e redução da superfície de ataque:** manter serviços atualizados, desativar protocolos desnecessários e remover contas e credenciais padrão.
7. **Privilégio mínimo:** conceder a cada usuário somente as permissões necessárias para suas atividades.

---

## ✅ Conclusão

O desafio permitiu compreender, de forma prática e em ambiente isolado, como ferramentas de reconhecimento e teste de autenticação podem revelar riscos relacionados a serviços expostos e credenciais frágeis.

Mais importante do que executar os testes foi relacionar os resultados às medidas de defesa: senhas robustas, MFA, controle de tentativas, atualização dos serviços e monitoramento contínuo.

**Projeto desenvolvido para fins educacionais — DIO | Cibersegurança do Zero.**
