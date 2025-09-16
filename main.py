import random
# CHYBA 1: chybí import time i rich knihovny, přesto je používáme


def get_random_number(minimum, maximum):
    # CHYBA 2: špatný název proměnné – maximuM (není definováno)
    return random.randint(minimum, maximuM)


def main():
    print("Vítej ve hře Hádej číslo!")
    # CHYBA 3: input vrací řetězec, zde chybí převod na int
    limit = input("Zadej horní hranici intervalu: ")

    secret = get_random_number(1, limit)

    # CHYBA 4: 'attempts' nikdy neinicializováno, ale používáme jej v cyklu
    guesses = []   # seznam všech tipů
    while attempts < 5:
        guess = int(input("Tvůj tip: "))
        if guess = secret:  # CHYBA 5: použito = místo ==
            print("Gratuluji, uhodl jsi číslo!")
            break
        elif guess < secret:
            print("Zkus větší číslo...")
        else:
            print("Zkus menší číslo...")
        attempts += 1
        guesses.append(guess)

        # CHYBA 6: voláme time.sleep, ale modul jsme nenaimportovali
        time.sleep(1)

    # CHYBA 7: špatné použití f-string
    print(f"Hledané číslo bylo: {secret" )

    # Zavoláme funkci na výpis statistiky
    show_stats(guesses, secret)


def show_stats(guesses, secret):
    # CHYBA 8: používáme Console a Table z knihovny rich, ale nejsou importované
    console = Console()
    table = Table(title="Statistika hry", show_lines=True)

    table.add_column("Pokus", justify="right")
    table.add_column("Hodnota", justify="right")

    for i, g in enumerate(guesses, start=1):
        result = "Správně!" if g == secret else "Špatně"
        table.add_row(str(i), f"{g} ({result})")

    console.print(table)


if __name__ == "__main__":
    main()
