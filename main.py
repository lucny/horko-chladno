import random
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

console = Console()

def pick_difficulty():
    console.rule("[bold cyan]Horko/Chladno – volba obtížnosti")
    console.print("Vyber obtížnost: [green]1[/green]=Lehká, [yellow]2[/yellow]=Střední, [red]3[/red]=Těžká")
    choice = Prompt.ask("Tvoje volba", choices=["1", "2", "3"], default="2")
    if choice == "1":
        return 1, 50, 8    # min, max, pokusy
    elif choice == "3":
        return 1, 200, 7
    else:
        return 1, 100, 7

def hint(secret, guess):
    diff = abs(secret - guess)
    if diff == 0:
        return "[bold green]Bingo![/bold green]"
    if diff <= 3:
        return "[bold red]Horko![/bold red]"
    if diff <= 10:
        return "[yellow]Vlažné[/yellow]"
    return "[blue]Chladno[/blue]"

def play_round(round_no):
    low, high, tries = pick_difficulty()
    secret = random.randint(low, high)
    attempts = 0
    guesses = []

    console.rule(f"[bold]Kolo {round_no}[/bold]")
    console.print(f"Hádej číslo v intervalu [cyan]{low}–{high}[/cyan]. Máš [magenta]{tries}[/magenta] pokusů.")

    while attempts < tries:
        raw = Prompt.ask(f"Tip #{attempts+1:02d}")
        try:
            g = int(raw)
        except ValueError:
            console.print("[red]Zadej celé číslo.[/red]")
            continue
        if g < low or g > high:
            console.print(f"[red]Mimo rozsah![/red] Zadej číslo {low}–{high}.")
            continue

        attempts += 1
        guesses.append(g)
        console.print(f"Nápověda: {hint(secret, g)}")

        if g == secret:
            return True, attempts, secret, guesses

        if g < secret:
            console.print("[italic]Zkus větší číslo…[/italic]")
        else:
            console.print("[italic]Zkus menší číslo…[/italic]")

    console.print(f"[red]Došly pokusy.[/red] Správné číslo bylo [bold]{secret}[/bold].")
    return False, attempts, secret, guesses

def show_summary(stats):
    table = Table(title="Souhrn hry", show_lines=True)
    table.add_column("Kolo", justify="right")
    table.add_column("Výsledek")
    table.add_column("Pokusy", justify="right")
    table.add_column("Tajné číslo", justify="right")
    table.add_column("Tipy")

    wins = 0
    for i, s in enumerate(stats, start=1):
        won, attempts, secret, guesses = s
        result = "[green]Vyhrál/a[/green]" if won else "[red]Prohrál/a[/red]"
        if won:
            wins += 1
        table.add_row(str(i), result, str(attempts), str(secret), ", ".join(map(str, guesses)))

    console.print()
    console.print(table)
    console.print(f"Výhra: {wins}/{len(stats)} kol ({wins/len(stats)*100:.1f} %).")

def main():
    console.print("[bold cyan]Vítej ve hře Horko/Chladno![/bold cyan]")
    console.print(f"Datum: {datetime.now():%d.%m.%Y %H:%M}")
    stats = []
    round_no = 1

    while True:
        won, attempts, secret, guesses = play_round(round_no)
        stats.append((won, attempts, secret, guesses))
        again = Prompt.ask("Chceš hrát další kolo? (y/n)", choices=["y", "n"], default="y")
        if again == "n":
            break
        round_no += 1

    show_summary(stats)
    console.print("[bold]Díky za hru![/bold]")

if __name__ == "__main__":
    main()
