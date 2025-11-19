import subprocess
from pathlib import Path
import shutil


def run_cmd(cmd, cwd):
    """
    Roda um comando no subprocess, mostra stdout e stderr.
    NÃO interrompe a execução se der código de erro != 0,
    apenas avisa.
    """
    print(f"\n>>> Rodando: {' '.join(cmd)}")
    resultado = subprocess.run(
        cmd,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    print("--------- STDOUT ---------")
    print(resultado.stdout)
    print("------- FIM STDOUT -------")

    if resultado.stderr.strip():
        print("--------- STDERR ---------")
        print(resultado.stderr)
        print("------- FIM STDERR -------")

    if resultado.returncode != 0:
        print(f"\n[AVISO] Comando retornou código {resultado.returncode}: {' '.join(cmd)}")
        print("       Vou continuar mesmo assim. Verifique as mensagens acima.")
    else:
        print(f"[OK] Comando finalizado sem erro: {' '.join(cmd)}")


def compilar_latex_com_biber(caminho_tex: str):
    """
    Compila um arquivo .tex usando:
        pdflatex -> biber -> pdflatex -> pdflatex

    Requisitos:
        - pdflatex no PATH
        - biber no PATH
        - arquivo .tex existente
    """
    caminho = Path(caminho_tex).resolve()

    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo .tex não encontrado: {caminho}")

    pasta = caminho.parent
    nome_tex = caminho.name        # ex: presentation_filled.tex
    nome_base = caminho.stem       # ex: presentation_filled

    print(f"Compilando arquivo: {nome_tex}")
    print(f"Diretório de trabalho: {pasta}\n")

    # Verificar se pdflatex e biber estão disponíveis
    if shutil.which("pdflatex") is None:
        raise FileNotFoundError(
            "Comando 'pdflatex' não encontrado no PATH.\n"
            "Verifique se MikTeX/TeX Live está instalado e se o diretório de binários "
            "foi adicionado ao PATH do sistema."
        )

    if shutil.which("biber") is None:
        raise FileNotFoundError(
            "Comando 'biber' não encontrado no PATH.\n"
            "Você está usando biblatex com backend=biber.\n"
            "Instale o Biber (via MiKTeX Console) ou ajuste o backend para 'bibtex' no LaTeX."
        )

    # 1) Primeira passada do pdflatex
    run_cmd(["pdflatex", "-interaction=nonstopmode", nome_tex], cwd=pasta)

    # 2) Rodar biber
    run_cmd(["biber", nome_base], cwd=pasta)

    # 3) Mais duas passadas de pdflatex
    run_cmd(["pdflatex", "-interaction=nonstopmode", nome_tex], cwd=pasta)
    run_cmd(["pdflatex", "-interaction=nonstopmode", nome_tex], cwd=pasta)

    print("\n======================================")
    print("Processo de compilação finalizado. 🚀")
    print(f"Verifique o PDF em: {caminho.with_suffix('.pdf')}")
    print("Se as referências ainda não aparecerem, veja as mensagens acima.")
    print("======================================\n")


if __name__ == "__main__":
    # >>>>> ALTERE AQUI O CAMINHO DO SEU .TEX <<<<<
    compilar_latex_com_biber(
        r"C:\Users\Emerson\Desktop\codes\latex\ed2\presentation_filled.tex"
    )
