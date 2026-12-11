# Simulação de Ataque Brute Force com Medusa e Kali Linux

Documentação do desafio prático de cibersegurança, com o objetivo de compreender o funcionamento de ataques de força bruta em ambiente controlado e as principais formas de mitigação.

---

## 🛠️ Ambiente e Ferramentas Utilizadas
* **Virtualizador:** Oracle VirtualBox (rede isolada / Host-Only)
* **Máquina Atacante:** Kali Linux
* **Máquina Alvo:** Metasploitable 2
* **Ferramentas:** Nmap e Medusa

---
## 🔍 1. Metasploitable 2

Utilizado para simularmos o ataque e conseguir o IP do alvo.

* Login: msfadmin
* Senha: msfadmin

Após logar, utilizar o comando a seguir para obter o IP da maquina: 

>ip a

<img width="720" height="400" alt="1° Utilizando Metasploitable 2 para utilziar o IP A para realizar simulação" src="https://github.com/user-attachments/assets/3f02899d-1aeb-4457-b00a-61ac13893d2a" />

## 🔍 1. Reconhecimento / Mapeamento
Antes do ataque, verifiquei a conectividade e os serviços ativos no alvo:

```bash
nmap -sV <IP_DO_ALVO>
```
Apos utilizar o comando, terminal retornara os serviços e versões que estão abertas no IP do alvo.

Foi identificado alguns services e version abertas:

* **Service**: FTP, SSH,TELNET, SMTP e etc...

* **Version**: VSFTPD 2.3.4, OpenSSH 4.7p1 e etc...


<img width="1920" height="974" alt="2° Identificação de portas abertas e serviços do IP Alvo" src="https://github.com/user-attachments/assets/a019ccaf-67db-4756-b512-90e76b4ffa67" />

---

## ⚡ 2. Execução do Ataque com Medusa

### Cenário 1: **ATAQUE FTP

Foco principal é o serviço FTP, com foco na porta 21, pois é uma porta comum para o serviço explorado, em caso a porta estiver aberta é notavel que esteja rodando em uma versão antiga e pode estar vuneravel.

Wordlist criada para verificar a vulnerabilidade:

* **User**: echo -e "user\nmsfadmin\nadmin\nroot" > users.txt
* **Password**: echo -e "123456\npassword\nqwerty\nmsfadmin" > pass.txt
* 
<img width="1920" height="974" alt="4° Criando Wordlist de Users e Password" src="https://github.com/user-attachments/assets/95b70c79-4b56-4f67-9808-8ed9360e7e8a" />

Wordlist criada com foco de identificar um padrão para facilitar as tentativas de invasão, para identificar vunerabilidade de usuarios e senhas

### Vericando se o serviço está ativo**
Usar comando a seguir + IP do alvo:

> ftp <IP_DO_ALVO>

<img width="1920" height="974" alt="5° Identificando se realmente está ativo" src="https://github.com/user-attachments/assets/48e50729-045a-48ba-ad4a-d88fe6490545" />

### Iniciando analise 

<img width="1920" height="974" alt="6° Codigo de ataque + Sucesso no reconhecimento de senha e login" src="https://github.com/user-attachments/assets/86057187-a5ae-48c7-a038-da0b9042f37e" />

```bash
medusa -h <IP_DO_ALVO> -U <USUARIO> -P <CAMINHO_DA_WORDLIST> -M <MODULO>
```

**Principais parâmetros utilizados:**
* `-h`: IP do alvo
* `-U`: Usuário único ou arquivo com lista de usuários
* `-P`: Senha única ou arquivo com lista de senhas (*wordlist*)
* `-M`: Módulo do protocolo/serviço testado (ex.: `ftp`, `smbnt`, `http`)


### Cenário 2: **FORMULARIO DVWA

1° Criação da Wordlist criada com foco de identificar um padrão para facilitar as tentativas de invasão, para identificar vunerabilidade de usuarios e senhas

Comandos utilizados:

* **User**:
> echo -e "user\nmsfadmin\nadmin\nroot" > users.txt
* **Password**:
> echo -e "123456\npassword\nqwerty\nmsfadmin" > pass.txt

<img width="1920" height="974" alt="1° Criando Wordlist de Users e Password" src="https://github.com/user-attachments/assets/0867d7a6-acfc-450e-87e4-ab08dd7f6589" />

2° Acessando o formalario:

Para acessar o DVWA precisamos utilizar o IP do alvo, então segue link:

> https//:<IP_DO_ALVO>/dvwa/login.php

<img width="1920" height="974" alt="2° Formulario" src="https://github.com/user-attachments/assets/dbe41a5b-a69d-4655-b406-e8eeb0bd7ab2" />

3° Acessando barra do desenvolverdor:

As ferramentas de desenvolvedor do navegador foram abertas para observar a comunicação entre o formulário e a aplicação.

<img width="1920" height="974" alt="3° Acessar barra de desenvolvedor" src="https://github.com/user-attachments/assets/94a38b39-8712-48eb-aa65-b8e4df07ad0a" />

4° Analisando netword e request para analisarmos o formulario

Na aba **Network/Rede**, foi feita uma tentativa manual de login para localizar a requisição enviada pelo formulário. Essa etapa ajuda a entender quais informações são transmitidas e como a aplicação responde.

<img width="1920" height="974" alt="4° Verificar em Network + Request para analise" src="https://github.com/user-attachments/assets/246e4540-edea-41c2-8cfd-1337852f9eb9" />]

5° Analisando requisição 

A requisição foi examinada para identificar, em termos gerais, o método utilizado, os campos enviados e as diferenças entre uma resposta de autenticação válida e uma inválida. Tokens, cookies e credenciais devem ser ocultados antes de compartilhar imagens ou publicar o README.

<img width="1920" height="974" alt="5° Identificar a Request do formulario" src="https://github.com/user-attachments/assets/21868c00-234c-4b92-afe9-499811fbe65e" />

6° Utilizando medusa + Script

```bash
medusa -h <IP_DO_ALVO> -U <USUARIO> -P <CAMINHO_DA_WORDLIST> -M <MODULO>
-m PAGE: '/caminho/da/pagina.php'\
-m FORM: '/requisição=do=formulario'\
-m 'FAIL=retorno_negativo_do_formulario' -t 6
```

<img width="1920" height="974" alt="6° Utilizando medusa + Script" src="https://github.com/user-attachments/assets/dc6e1a3f-705c-435c-af47-e00b1a142e20" />

7° Retorno da Medusa com a senha correta:

Esse resultado demonstra a importância de limitar tentativas e monitorar falhas de autenticação, conforme imagem a baixo do resultado:

<img width="1920" height="974" alt="7° Analisando e essa foi a senha e login certa que nos retornou 3-4" src="https://github.com/user-attachments/assets/8514fed1-e432-489f-96eb-9196e0db0487" />

8° Formulario acessado com sucesso:

<img width="1920" height="974" alt="8° Formulario Invadido com sucesso" src="https://github.com/user-attachments/assets/cc46fe5b-f539-455d-bcf2-1b389cb8b6f0" />


### Cenário 3: SMB

1° Criação da Wordlist criada com foco de identificar um padrão para facilitar as tentativas de invasão, para identificar vunerabilidade de usuarios e senhas


<img width="1920" height="974" alt="1° Criado Wordlist User and Pass" src="https://github.com/user-attachments/assets/b2992af3-cd0d-4d3b-9201-5689e50137b0" />

2° Enumeração de usuarios e numfourlinux

<img width="1920" height="974" alt="2° Enumeração de usuarios enumforlinux" src="https://github.com/user-attachments/assets/e627d44d-ee9f-41fa-8825-6a891cb42e25" />
 
3° Utilizando Medusa com Spray

<img width="1920" height="974" alt="3° Utilizando medusa para com tecnica spray" src="https://github.com/user-attachments/assets/309045d8-50a8-484d-8687-3a1f3acf3ff1" />

4° Identificando se resultado foi positivo:

<img width="1920" height="974" alt="4° Identificando se usuario é ADM ou existe" src="https://github.com/user-attachments/assets/88838f4e-e739-460c-955f-99ef9625c00e" />
---

## 📊 3. Resultados Obtidos
*(Resuma o que aconteceu: o Medusa conseguiu descobrir as credenciais? Quanto tempo levou? O que isso mostrou na prática?)*

---

## 🛡️ 4. Medidas de Mitigação e Defesa
Para proteger sistemas reais contra ataques de força bruta, recomenda-se:
1. **Políticas de senhas fortes:** evitar senhas padrão ou presentes em *wordlists* comuns.
2. **Bloqueio de conta (*Account Lockout*):** limitar tentativas consecutivas de login falhas.
3. **Ferramentas de proteção (IPS):** utilizar soluções como **Fail2ban** para bloquear IPs suspeitos automaticamente.
4. **Autenticação Multifator (MFA):** impedir acesso apenas com usuário e senha.
°
