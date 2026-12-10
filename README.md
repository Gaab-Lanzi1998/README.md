# Simulação de Ataque Brute Force com Medusa e Kali Linux

Documentação do desafio prático de cibersegurança, com o objetivo de compreender o funcionamento de ataques de força bruta em ambiente controlado e as principais formas de mitigação.

> ⚠️ **Aviso Ético:** Todos os testes descritos foram realizados exclusivamente em um laboratório virtualizado e isolado, apenas para fins educacionais.

---

## 🛠️ Ambiente e Ferramentas Utilizadas
* **Virtualizador:** Oracle VirtualBox (rede isolada / Host-Only)
* **Máquina Atacante:** Kali Linux
* **Máquina Alvo:** Metasploitable 2
* **Ferramentas:** Nmap e Medusa

---

## 🔍 1. Reconhecimento / Mapeamento
Antes do ataque, verifiquei a conectividade e os serviços ativos no alvo:

```bash
nmap -sV <IP_DO_ALVO>
```
Apos utilizar o comando, terminal retornara os serviços e versões que estão abertas no IP do alvo.

<img width="1920" height="974" alt="2° Identificação de portas abertas e serviços do IP Alvo" src="https://github.com/user-attachments/assets/a019ccaf-67db-4756-b512-90e76b4ffa67" />

Foi identificado alguns services e version abertas:

* **Service**: FTP, SSH,TELNET, SMTP e etc...

* **Version**: VSFTPD 2.3.4, OpenSSH 4.7p1 e etc...

---

## ⚡ 2. Execução do Ataque com Medusa

### Cenário 1: **ATAQUE FTP

Foco principal é o serviço FTP, com foco na porta 21, pois é uma porta comum para o serviço explorado, em caso a porta estiver aberta é notavel que esteja rodando em uma versão antiga e pode estar vuneravel.

Wordlist criada para verificar a vulnerabilidade:

* **User**: echo -e "user\nmsfadmin\nadmin\nroot" > users.txt
* **Password**: echo -e "123456\npassword\nqwerty\nmsfadmin" > pass.txt

Wordlist criada com foco de identificar um padrão para facilitar as tentativas de invasão, para identificar vunerabilidade de usuarios e senhas

*(Descreva qual wordlist usou e qual foi o objetivo do teste.)*

```bash
medusa -h <IP_DO_ALVO> -U <USUARIO> -P <CAMINHO_DA_WORDLIST> -M <MODULO>
```

**Principais parâmetros utilizados:**
* `-h`: IP do alvo
* `-u` / `-U`: Usuário único ou arquivo com lista de usuários
* `-p` / `-P`: Senha única ou arquivo com lista de senhas (*wordlist*)
* `-M`: Módulo do protocolo/serviço testado (ex.: `ftp`, `smbnt`, `http`)

![Evidência do ataque](./images/print-ataque.png)

*(Se você fez mais de um cenário na aula — por exemplo, testando outro protocolo ou criando sua própria wordlist — repita este bloco como "Cenário 2".)*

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
