#!/usr/bin/env bash
# Demonstra os comandos do guia em uma pasta temporária, apagada no final.
set -euo pipefail

pasta=$(mktemp -d)
trap 'rm -rf -- "$pasta"' EXIT
cd "$pasta"

titulo() { printf '\n== %s ==\n' "$1"; }

titulo 'Criar, copiar, mover e renomear'
mkdir -p projeto/{src,docs}
touch projeto/docs/notas.txt
echo 'print("olá")' > projeto/src/app.py
cp -r projeto copia
mv copia/docs/notas.txt copia/docs/anotacoes.txt
find . -type f | sort

titulo 'Ver e procurar conteúdo'
seq 1 20 > numeros.txt
head -n 2 numeros.txt
tail -n 2 numeros.txt
grep -rn 'print' .
find . -name '*.txt' | sort

titulo 'Permissões'
whoami
chmod 600 projeto/docs/notas.txt
stat -c '%A %n' projeto/docs/notas.txt
chmod u+x projeto/src/app.py
stat -c '%A %n' projeto/src/app.py

titulo 'Redirecionamento e pipes'
echo 'primeira linha' > saida.txt
echo 'segunda linha' >> saida.txt
ls pasta_que_nao_existe 2> erros.txt || true
cat saida.txt
printf 'b\na\nb\n' | sort | uniq -c

titulo 'Variáveis de ambiente'
export MINHA_VARIAVEL='olá'
# As aspas simples são de propósito: quem lê a variável é o processo filho.
# shellcheck disable=SC2016
bash -c 'echo "O processo filho recebeu: $MINHA_VARIAVEL"'

titulo 'Processos'
sleep 60 &
pid=$!
ps -p "$pid" -o pid,comm
kill "$pid"
wait "$pid" 2> /dev/null || echo "Processo $pid encerrado"

titulo 'Apagar'
rm -r copia
ls
