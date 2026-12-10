# Postador do Dia — TESTE SECO
# Este programa NAO posta nada. Ele so le a pasta
# C:\postagens-do-dia\ e mostra na tela o que seria postado.
# Para rodar: clique duas vezes neste arquivo (precisa do Python instalado).

import os
from pathlib import Path

PASTA = Path(r"C:\postagens-do-dia")


def main():
    print("=== POSTADOR DO DIA - TESTE SECO ===")
    print("Este teste NAO posta nada. So mostra o que seria postado.\n")

    if not PASTA.exists():
        print("A pasta", PASTA, "nao existe ainda.")
        print("Crie ela e coloque uma subpasta por post. Exemplo:")
        print("  C:\\postagens-do-dia\\post-01\\video.mp4")
        print("  C:\\postagens-do-dia\\post-01\\legenda.txt")
        print("  C:\\postagens-do-dia\\post-01\\pronto.txt")
        input("\nPressione ENTER para fechar.")
        return

    pastas = [p for p in sorted(PASTA.iterdir()) if p.is_dir()]

    if not pastas:
        print("A pasta esta vazia. Coloque uma subpasta por post (ex.: post-01).")
        input("\nPressione ENTER para fechar.")
        return

    print("Encontrei", len(pastas), "post(s):\n")

    for i, p in enumerate(pastas, 1):
        arquivos = sorted([f.name for f in p.iterdir() if f.is_file()])
        pronto = "pronto.txt" in arquivos
        legenda = "legenda.txt" in arquivos
        midia = [a for a in arquivos
                 if a.lower().endswith((".mp4", ".jpg", ".jpeg", ".png"))]

        print(str(i) + ". " + p.name)
        if midia:
            print("   Midia: " + ", ".join(midia))
        else:
            print("   Midia: NENHUMA - falta o video ou a imagem")
        print("   Legenda: " + ("sim" if legenda else "NAO - falta o legenda.txt"))
        if pronto and legenda and midia:
            print("   Pronto para postar: SIM")
        else:
            print("   Pronto para postar: nao")
        print()

    print("Fim do teste. Nada foi postado.")
    input("\nPressione ENTER para fechar.")


if __name__ == "__main__":
    main()
