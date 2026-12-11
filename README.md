# Laboratório de Segurança: autenticação e serviços legados

Relatório de um laboratório local com Kali Linux, Metasploitable 2 e DVWA. O exercício avaliou exposição de serviços e controles de autenticação em uma rede isolada, com foco nos riscos e nas medidas de defesa.

> **Escopo:** atividade educacional realizada em máquinas virtuais próprias, conectadas por uma rede Host-Only. Não execute testes em sistemas sem autorização explícita.

## Sumário

- [Ambiente](#ambiente)
- [Comandos e ferramentas](#comandos-e-ferramentas)
- [Cenários e resultados](#cenários-e-resultados)
- [Conclusões e recomendações](#conclusões-e-recomendações)
- [Tratamento das capturas](#tratamento-das-capturas)

## Ambiente

| Componente | Configuração |
| --- | --- |
| Virtualização | Oracle VirtualBox |
| Rede | Host-Only, isolada |
| Máquina de análise | Kali Linux |
| Alvos de laboratório | Metasploitable 2 e DVWA |
| Ferramentas observadas | Nmap, Medusa, enum4linux, smbclient e ferramentas do navegador |

O endereço IP deve ser obtido no próprio laboratório e será referido abaixo como `<IP_DO_LAB>`.

## Comandos e ferramentas

Os comandos abaixo são os que aparecem nas evidências e servem para identificar o host e validar conectividade ou serviço. Os valores de usuário, senha e endereço foram omitidos.

| Comando/ferramenta | Uso no exercício |
| --- | --- |
| `ip a` | Consultar os endereços de rede da máquina virtual. |
| `ping -c 3 <IP_DO_LAB>` | Verificar se o alvo responde na rede isolada. |
| `nmap -sV <IP_DO_LAB>` | Registrar portas e versões de serviços expostos no laboratório. |
| `ftp <IP_DO_LAB>` | Confirmar que o serviço FTP responde e observar o banner. |
| `echo -e` | Criar arquivos de teste locais; os valores usados não são reproduzidos aqui. |
| `enum4linux` / `smbclient` | Observar informações e acesso SMB no alvo autorizado. |
| Medusa | Ferramenta usada nos testes controlados de autenticação; os parâmetros e listas de tentativas foram omitidos. |
| DevTools do navegador | Inspecionar a requisição manual do formulário DVWA e a resposta da aplicação. |

## Cenários e resultados

### 1. Descoberta do host e inventário de serviços

**O que foi feito:** o endereço da interface foi consultado no Metasploitable 2. Em seguida, a conectividade foi verificada e os serviços do alvo foram inventariados.

**Comandos registrados:** `ip a`, `ping -c 3 <IP_DO_LAB>` e `nmap -sV <IP_DO_LAB>`.

**Evidência:** a captura mostra o host respondendo e diversos serviços expostos, incluindo FTP, SSH, HTTP e SMB. A identificação de versões antigas indica necessidade de atualização e revisão da superfície de ataque.

![Saída de ip a no Metasploitable 2](https://github.com/user-attachments/assets/3f02899d-1aeb-4457-b00a-61ac13893d2a)

![Inventário de serviços do host de laboratório](https://github.com/user-attachments/assets/a019ccaf-67db-4756-b512-90e76b4ffa67)

**Resultado: positivo.** O host foi localizado e a exposição de serviços foi documentada.

### 2. Serviço FTP

**O que foi feito:** a conexão manual ao FTP confirmou que o serviço estava ativo. As evidências também registram um teste controlado de autenticação no laboratório.

**Comando registrado:** `ftp <IP_DO_LAB>`. Medusa também foi usada para avaliar a resistência da autenticação, mas sua linha de execução e as listas não são publicadas.

**Evidência:** a conexão FTP respondeu com o banner do serviço; uma tentativa manual exibida na captura terminou em falha. Outra captura registra uma combinação aceita durante o teste controlado. As credenciais foram deliberadamente omitidas.

![Conexão manual ao serviço FTP no laboratório](https://github.com/user-attachments/assets/48e50729-045a-48ba-ad4a-d88fe6490545)

**Resultado: positivo.** O teste encontrou uma credencial fraca no ambiente de laboratório, demonstrando o risco de senhas previsíveis e de manter FTP sem proteção adequada.

### 3. Formulário de autenticação DVWA

**O que foi feito:** o formulário de login foi aberto no navegador e uma tentativa manual foi acompanhada na aba Network. A requisição observada era um `POST`, e a resposta retornou ao formulário com falha de autenticação.

**Ferramentas registradas:** DevTools do navegador e Medusa. Os campos enviados, parâmetros e valores de autenticação não são reproduzidos.

**Análise do resultado:** a saída atribuída ao teste automatizado contém avisos de método/parâmetro inválido. Por isso, as linhas de “sucesso” dessa saída não bastam para comprovar o resultado; é necessário corrigir a configuração e repetir a validação em uma cópia local do DVWA.

**Resultado: parcial/inconclusivo.** A inspeção da requisição manual funcionou e confirmou a resposta de falha; o resultado positivo do teste automatizado não foi validado com segurança.

### 4. Serviço SMB

**O que foi feito:** foram observadas informações de compartilhamento/usuários e realizado um teste de autenticação limitado no SMB do alvo de laboratório.

**Ferramentas registradas:** enum4linux, Medusa e smbclient. Os parâmetros exatos, nomes de conta e credenciais foram omitidos.

**Análise do resultado:** a evidência registra uma autenticação aceita e acesso a um compartilhamento administrativo no ambiente de teste. Isso indica que a conta usada possuía permissões elevadas.

**Resultado: positivo.** O acesso SMB foi confirmado no laboratório; em um sistema real, esse nível de exposição exigiria contenção e revisão imediata das permissões.

## Conclusões e recomendações

- Atualizar ou desativar serviços legados que não sejam necessários.
- Substituir FTP sem criptografia por SFTP ou FTPS e proteger credenciais em trânsito.
- Remover contas e senhas padrão; usar senhas únicas e fortes e MFA quando disponível.
- Aplicar limitação progressiva de tentativas, alertas e bloqueio proporcional contra tentativas repetidas.
- Restringir SMB à rede necessária, desativar acesso convidado e revisar compartilhamentos administrativos.
- Registrar tentativas de autenticação e monitorar padrões anormais.
- Revalidar qualquer resultado automatizado na interface e nos registros do serviço; uma mensagem de “sucesso” isolada não é evidência suficiente.

## Tratamento das capturas

Algumas capturas originais exibiam credenciais, campos de formulário ou resultados de autenticação em texto legível. Elas foram removidas deste relatório para evitar divulgar esses dados. Antes de republicar evidências, use cópias redigidas e oculte senhas, nomes de usuário, tokens, cookies e dados de rede que não sejam necessários. Se alguma credencial capturada ainda for reutilizada em outro ambiente, troque-a.
