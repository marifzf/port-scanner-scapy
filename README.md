# 🔍 Mini-Nmap com Scapy

Scanner de rede em Python inspirado no **Nmap**, feito com a biblioteca **Scapy**.
Ele descobre quais hosts estão ativos na rede, verifica o estado das portas com três técnicas de scan e tenta identificar o sistema operacional dos alvos.

Projeto desenvolvido durante o estágio em Segurança Cibernética, com o objetivo de entender na prática como o Nmap funciona por dentro.

---

## ✨ Funcionalidades

- **Alvos flexíveis:** IP único, rede inteira em notação CIDR (`192.168.0.0/24`) ou nome de domínio (`scanme.nmap.org`)
- **Seleção de portas:** porta única, lista, faixa ou combinação (`22,80,100-200`)
- **Ping sweep:** descobre quais hosts estão ativos antes de escanear
- **Três técnicas de scan:**
  - **SYN scan** (`-sS`), o padrão
  - **Xmas scan** (`-sX`)
  - **UDP scan** (`-sU`)
- **Detecção de sistema operacional** (`-O`) pelo TTL da resposta
- **Timeout configurável** (`-t`)
- Interface de linha de comando com **argparse**, nos moldes do Nmap

---

## 📋 Requisitos

- **Linux** (testado no Kali Linux)
- **Python 3**
- **Scapy**
- Permissão de **root** (`sudo`), porque o Scapy monta pacotes "na mão" usando *raw sockets*

---

### Opções

| Opção | Descrição | Padrão |
|---|---|---|
| `ALVO` | IP, rede CIDR ou nome de domínio | obrigatório |
| `-p`, `--portas` | Portas a escanear: `22`, `22,80`, `1-1024`, `22,80,100-200` | `1-1024` |
| `-sS` | SYN scan | usado se nenhum scan for escolhido |
| `-sX` | Xmas scan | |
| `-sU` | UDP scan | |
| `-sn` | Só faz o ping sweep, sem escanear portas | |
| `-Pn` | Pula o ping sweep e escaneia todos os alvos | |
| `-O` | Tenta descobrir o sistema operacional | |
| `-t`, `--timeout` | Segundos esperando resposta em cada pacote | `2` |
| `-h`, `--help` | Mostra a ajuda | |


## 🗂️ Estrutura do projeto

```text
portScan/
├── main.py         # Ponto de entrada: lê os argumentos e organiza o fluxo
├── alvos.py        # Converte o alvo (IP, CIDR ou domínio) numa lista de IPs
├── portas.py       # Converte o texto das portas numa lista de números e valida
├── ping_sweep.py   # Descoberta de hosts ativos com ICMP Echo Request
├── syn_scan.py     # SYN scan
├── xmas_scan.py    # Xmas scan
├── udp_scan.py     # UDP scan
└── os_detect.py    # Palpite de sistema operacional pelo TTL
```

## 🧠 Como funciona

### Ping sweep

Envia um **ICMP Echo Request** (tipo 8) para cada alvo. Quem responde com **Echo Reply** (tipo 0) é considerado ativo, e só esses são escaneados.

### SYN scan (`-sS`)

Envia um pacote TCP com a flag **SYN**, o primeiro passo do *three-way handshake*, e não completa a conexão (*half-open*).

| Resposta | Estado |
|---|---|
| SYN/ACK | **Open** |
| RST/ACK | **Closed** |
| Nenhuma resposta | **Filtered** |
| ICMP tipo 3 (códigos 1, 2, 3, 9, 10, 13) | **Filtered** |

### Xmas scan (`-sX`)

Envia um pacote TCP com as flags **FIN, PSH e URG** ligadas ("acesas como uma árvore de Natal"). Pela RFC 793, uma porta fechada deve responder com RST, e uma porta aberta deve ignorar o pacote.

| Resposta | Estado |
|---|---|
| RST | **Closed** |
| Nenhuma resposta | **Open/Filtered** |
| ICMP tipo 3 (códigos 1, 2, 3, 9, 10, 13) | **Filtered** |

### UDP scan (`-sU`)

Envia um datagrama UDP vazio para a porta.

| Resposta | Estado |
|---|---|
| Resposta UDP | **Open** |
| ICMP tipo 3, código 3 (*port unreachable*) | **Closed** |
| ICMP tipo 3 (códigos 1, 2, 9, 10, 13) | **Filtered** |
| Nenhuma resposta | **Open/Filtered** |

### Detecção de sistema operacional (`-O`)

Cada sistema operacional define um **TTL inicial** diferente para os pacotes que envia, e cada roteador no caminho diminui esse valor em 1. Olhando o TTL da resposta a um ping, dá para fazer um palpite:

| TTL recebido | Palpite |
|---|---|
| até 64 | Linux / Unix |
| de 65 a 128 | Windows |
| acima de 128 | Equipamento de rede |

---

## ⚠️ Limitações

- **A detecção de S.O. é só um palpite.** Ela usa apenas o TTL, enquanto o Nmap compara dezenas de características com um banco de milhares de impressões digitais. O TTL inicial também pode ser alterado pelo administrador do sistema.
- **Hosts que bloqueiam ping parecem desligados** no ping sweep. Nesses casos, use `-Pn`.
- **Com `-Pn`, um host desligado aparece com as portas como Filtered**, porque nos dois casos não há resposta.
- **O Xmas scan não funciona contra Windows**, que não segue a RFC 793 nesse ponto.
- **Os scans são sequenciais** (uma porta de cada vez), então faixas grandes demoram.
- **Só IPv4.**
- **Não é possível escanear o próprio IP da placa de rede** com o Scapy. Para testar localmente, use `127.0.0.1`.

---

## 🔒 Uso responsável

Esta ferramenta foi feita para **fins educacionais**.
Escanear redes e sistemas **sem autorização** pode ser ilegal (no Brasil, por exemplo, pela Lei 12.737/2012) e pode ser interpretado como um ataque.

Use apenas:
- na sua própria máquina (`127.0.0.1`) e nas suas máquinas virtuais;
- em redes onde você tem **permissão por escrito**;
- no `scanme.nmap.org`, que o próprio projeto Nmap disponibiliza para testes (com moderação).

---
- [Nmap Reference Guide](https://nmap.org/book/man.html)
- [RFC 793 / RFC 9293: Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293)
- [RFC 792: Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792)
