#!/usr/bin/env bash
# Compacta uma pasta em .tar.gz com a data no nome.
# Uso: ./backup.sh PASTA [DESTINO]   (destino padrão: ~/backups)
set -euo pipefail

if [[ $# -lt 1 || $# -gt 2 ]]; then
    echo "Uso: $0 PASTA [DESTINO]" >&2
    exit 1
fi

if [[ ! -d $1 ]]; then
    echo "A pasta \"$1\" não existe." >&2
    exit 1
fi

origem=$(realpath -- "$1")
destino=${2:-$HOME/backups}

# Um backup dentro da própria pasta seria incluído nele mesmo.
if [[ "$(realpath -m -- "$destino")/" == "$origem/"* ]]; then
    echo 'O destino não pode ficar dentro da pasta de origem.' >&2
    exit 1
fi

mkdir -p -- "$destino"
arquivo="$destino/$(basename -- "$origem")_$(date +%Y-%m-%d_%H-%M-%S).tar.gz"
parcial="$arquivo.parcial"

# Se algo falhar, não deixa um arquivo incompleto parecendo um backup bom.
trap 'rm -f -- "$parcial"' EXIT
tar -czf "$parcial" -C "$(dirname -- "$origem")" -- "$(basename -- "$origem")"
mv -- "$parcial" "$arquivo"

echo "Backup criado: $arquivo ($(du -h -- "$arquivo" | cut -f1))"
