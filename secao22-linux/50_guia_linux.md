# Exercício 50: prática no terminal

Os comandos mais usados no Linux. Para ver vários deles funcionando, rode `./pratica.sh`, que trabalha em uma pasta temporária.

Para saber mais sobre qualquer comando: `man ls` ou `ls --help`.

## 1. Navegar

| Comando | O que faz |
|---|---|
| `pwd` | mostra a pasta atual |
| `ls -lah` | lista tudo, com detalhes e tamanhos legíveis |
| `cd pasta` | entra na pasta |
| `cd ..` | volta uma pasta |
| `cd -` | volta para a pasta anterior |
| `cd` | vai para a sua pasta pessoal |
| `tree -L 2` | mostra a árvore com dois níveis (talvez precise instalar) |

## 2. Arquivos e pastas

| Comando | O que faz |
|---|---|
| `touch notas.txt` | cria um arquivo vazio |
| `mkdir -p a/b/c` | cria as pastas que faltarem |
| `cp origem destino` | copia um arquivo |
| `cp -r pasta copia` | copia uma pasta |
| `mv antigo novo` | move ou renomeia |
| `rm arquivo` | apaga um arquivo |
| `rm -r pasta` | apaga uma pasta |

Cuidado com `rm -rf pasta`: ele apaga sem perguntar e não há lixeira. Antes, confira com `pwd` e `ls` o que será apagado. Nos scripts, use aspas (`rm -rf -- "$pasta"`), porque uma variável vazia ou com espaços pode apagar o que não devia.

## 3. Ver e procurar

| Comando | O que faz |
|---|---|
| `cat arquivo` | mostra o arquivo inteiro |
| `less arquivo` | mostra por páginas (`/` procura, `q` sai) |
| `head -n 5 arquivo` | primeiras cinco linhas |
| `tail -n 5 arquivo` | últimas cinco linhas |
| `tail -f registro.log` | acompanha o arquivo em tempo real (`Ctrl+C` sai) |
| `grep -rn 'texto' .` | procura um texto em todos os arquivos |
| `find . -name '*.py'` | procura arquivos pelo nome |
| `find . -size +10M` | procura arquivos com mais de 10 MB |

## 4. Permissões e usuários

`ls -l` mostra algo como `-rwxr-x---`. Depois do tipo, são três grupos: dono, grupo e outros.

| Letra | Número | Significado |
|---|---|---|
| `r` | 4 | ler |
| `w` | 2 | escrever |
| `x` | 1 | executar (ou entrar, se for pasta) |

Os números se somam: `750` é `rwx` (7) para o dono, `r-x` (5) para o grupo e nada (0) para os outros.

| Comando | O que faz |
|---|---|
| `chmod +x script.sh` | permite executar |
| `chmod 600 segredo.txt` | só o dono lê e escreve |
| `sudo chown usuario:grupo arquivo` | muda o dono e o grupo |
| `whoami` | mostra o seu usuário |
| `sudo comando` | executa como administrador |

## 5. Redirecionamento, variáveis e processos

| Comando | O que faz |
|---|---|
| `comando > arquivo` | salva a saída, substituindo o arquivo |
| `comando >> arquivo` | acrescenta a saída no fim |
| `comando 2> erros.txt` | salva só os erros |
| `comando1 \| comando2` | a saída do primeiro vira a entrada do segundo |
| `export NOME=valor` | cria uma variável de ambiente |
| `echo $PATH` | mostra onde o sistema procura programas |
| `ps aux` | lista os processos |
| `top` | acompanha os processos (`q` sai) |
| `kill PID` | pede para o processo encerrar |
| `kill -9 PID` | força o encerramento, como último recurso |

Exemplo com pipes, para ver as cinco maiores pastas:

```bash
du -sh */ | sort -rh | head -n 5
```

## 6. Script de backup

[`backup.sh`](backup.sh) compacta uma pasta em `.tar.gz` com a data no nome:

```bash
./backup.sh ~/Documentos ~/backups
```

Para conferir e restaurar:

```bash
tar -tzf ~/backups/Documentos_2026-01-31_10-00-00.tar.gz
tar -xzf ~/backups/Documentos_2026-01-31_10-00-00.tar.gz -C /tmp
```

Para rodar todo dia às 2h, abra o agendador com `crontab -e` e acrescente:

```text
0 2 * * * /caminho/do/backup.sh /home/usuario/Documentos /home/usuario/backups
```
