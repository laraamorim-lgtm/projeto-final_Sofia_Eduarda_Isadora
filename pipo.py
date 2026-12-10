import os
import subprocess
import sys
import time

ARQUIVO_EMOJI = "emoji_pipo.txt"

EMOJIS = {
    "dormir": "💤",
    "comer": "🍖",
    "picole": "🍨",
    "acordar": "👀",
    "brincar": "🎾",
}


def set_emoji(estado: str):
    """Chame isso no seu código quando o boneco mudar de ação."""
    emoji = EMOJIS.get(estado, estado)
    with open(ARQUIVO_EMOJI, "w", encoding="utf-8") as f:
        f.write(emoji)


def rodar_tela_emojis():
    """Mostra APENAS um emoji na tela e troca na hora quando muda."""
    ultimo_emoji = None
    set_emoji("acordar")

    while True:
        if os.path.exists(ARQUIVO_EMOJI):
            with open(ARQUIVO_EMOJI, "r", encoding="utf-8") as f:
                emoji_atual = f.read().strip()

            # Só redesenha quando o emoji realmente mudou
            if emoji_atual and emoji_atual != ultimo_emoji:
                ultimo_emoji = emoji_atual

                # Limpa o terminal para o emoji anterior sumir
                os.system("cls" if os.name == "nt" else "clear")
                print("\n" * 5)
                print(f"              {emoji_atual}              ")
                print("\n" * 5)

        time.sleep(0.15)


def abrir_terminal_emojis():
    """Abre um segundo terminal rodando o modo só de emojis."""
    if os.name == "nt":
        subprocess.Popen(
            [sys.executable, os.path.abspath(__file__), "--emojis"],
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )
    else:
        subprocess.Popen([sys.executable, os.path.abspath(__file__), "--emojis"])


if __name__ == "__main__":
    if "--emojis" in sys.argv:
        rodar_tela_emojis()
    else:
        abrir_terminal_emojis()
        print("Terminal de emojis iniciado! Use set_emoji('dormir'), set_emoji('comer'), etc.")