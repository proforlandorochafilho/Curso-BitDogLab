#!/usr/bin/env bash
# O teste usa o compilador C do computador e simula as chamadas à placa.
set -euo pipefail
cd "$(dirname "$0")/.."
for programa in cmake ninja ctest cc; do
    if ! command -v "$programa" >/dev/null 2>&1; then
        printf 'Erro: ferramenta obrigatoria nao encontrada: %s\n' "$programa" >&2
        exit 127
    fi
done
temporario=$(mktemp -d)
trap 'rm -rf "$temporario"' EXIT
cmake -S Testes -B "$temporario" -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build "$temporario" --parallel 4
ctest --test-dir "$temporario" --output-on-failure
