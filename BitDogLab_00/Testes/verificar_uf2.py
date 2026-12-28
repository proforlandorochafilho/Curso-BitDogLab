#!/usr/bin/env python3
"""Valida os 18 firmware UF2 gerados pelo Modulo 00."""

from pathlib import Path
import sys

ALVOS = (
    "P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08", "P09", "P10",
    "E03_V1", "P05_GP18", "P06_GP18", "P07_GP18", "P08_GP18",
    "P09_GP18", "P10_GP18_GP19", "E03_V1_GP18_GP19",
)

UF2_MAGIC_INICIO = bytes((0x55, 0x46, 0x32, 0x0A))
UF2_MAGIC_FIM = bytes((0x30, 0x6F, 0xB1, 0x0A))
TAMANHO_BLOCO = 512


def conferir(alvo: str, arquivo: Path) -> list[str]:
    erros = []
    if not arquivo.is_file():
        return [f"{alvo}: arquivo ausente"]

    dados = arquivo.read_bytes()
    if not dados:
        return [f"{alvo}: arquivo vazio"]
    if len(dados) % TAMANHO_BLOCO:
        erros.append(f"{alvo}: tamanho {len(dados)} nao e multiplo de 512 bytes")

    for deslocamento in range(0, len(dados), TAMANHO_BLOCO):
        bloco = dados[deslocamento:deslocamento + TAMANHO_BLOCO]
        if len(bloco) < TAMANHO_BLOCO:
            break
        if bloco[:4] != UF2_MAGIC_INICIO:
            erros.append(f"{alvo}: bloco {deslocamento // TAMANHO_BLOCO} com magic inicial invalido")
        if bloco[508:] != UF2_MAGIC_FIM:
            erros.append(f"{alvo}: bloco {deslocamento // TAMANHO_BLOCO} com magic final invalido")
    return erros


def main() -> int:
    raiz = Path(__file__).resolve().parent.parent
    pasta_build = raiz / "build"
    erros = []
    for alvo in ALVOS:
        erros.extend(conferir(alvo, pasta_build / f"{alvo}.uf2"))

    if erros:
        print("Validacao UF2 falhou:", file=sys.stderr)
        for erro in erros:
            print(f"- {erro}", file=sys.stderr)
        return 1

    print(f"Validacao UF2 concluida: {len(ALVOS)} arquivos validos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
