from src.calculatrice import Calculatrice

def main():
    calc = Calculatrice()
    
    # Démonstrations
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"5 - 3 = {calc.sub(5, 3)}")
    print(f"5 * 3 = {calc.mul(5, 3)}")
    print(f"5 / 3 = {calc.div(5, 3)}")
    
    # Test division par zéro
    try:
        calc.div(5, 0)
    except ValueError as e:
        print(f"Erreur capturée : {e}")

if __name__ == "__main__":
    main()