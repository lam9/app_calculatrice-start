class Calculatrice:
    """Calculatrice effectuant les opérations de base."""
    
    def add(self, a: float, b: float) -> float:
        """Retourne la somme de a et b.

        Exemples:

        >>> c = Calculatrice()
        >>> c.add(1, 2)
        3
        >>> c.add(2.5, 0.5)
        3.0
        >>> c.add(-1, 1)
        0
        """
        return a + b
    
    def sub(self, a: float, b: float) -> float:
        """Retourne la différence a - b.

        Exemples:

        >>> c = Calculatrice()
        >>> c.sub(5, 3)
        2
        >>> c.sub(2.5, 1.5)
        1.0
        >>> c.sub(-1, -1)
        0
        """
        return a - b
    
    def mul(self, a: float, b: float) -> float:
        """Retourne le produit de a et b.

        Exemples:

        >>> c = Calculatrice()
        >>> c.mul(3, 4)
        12
        >>> c.mul(2.5, 2)
        5.0
        >>> c.mul(0, 5)
        0
        """
        return a * b
    
    def div(self, a: float, b: float) -> float:
        """Retourne la division a / b.

        Lève ValueError si b == 0.

        Exemples:

        >>> c = Calculatrice()
        >>> c.div(10, 2)
        5.0
        >>> c.div(5, 2)
        2.5
        >>> c.div(0, 1)
        0.0
        >>> c.div(1, 0)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ValueError: division by zero
        """
        if b == 0:
            raise ValueError("division by zero")
        return a / b

    def pow(self, a: float, b: float) -> float:
        """Retourne a élevé à la puissance b (a ** b).

        Comportement:
        - Utilise l'opérateur Python `**` pour le calcul.
        - Si a == 0 et b < 0, l'opération n'est pas définie (division par zéro) et
            Python lève un ZeroDivisionError ; la méthode laisse passer cette
            exception.

        Exemples:

        >>> c = Calculatrice()
        >>> c.pow(2, 3)
        8
        >>> c.pow(4, 0.5)
        2.0
        >>> c.pow(9, 0.5)
        3.0
        >>> c.pow(0, 2)
        0
        >>> c.pow(0, -1)  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ZeroDivisionError: 0.0 cannot be raised to a negative power
        """
        if a==0 and b < 0:
            raise ZeroDivisionError("Division par zéro cachée dans la puissance ")
        return a ** b
        

       