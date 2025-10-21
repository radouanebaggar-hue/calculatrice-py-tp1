""" TP 1 
   NOM: BAGGAR
   PRENOM:RADOUANE 
   FILIERE: MTA1 """
# historique des opérations effectuées
historique=[]
def ajouter_historique(operation: str) -> None:
    """Ajoute une opération à l'historique."""
    historique.append(operation)    
# Fonctions de calcul de base
def addition(a: float, b: float) -> float:
    """Retourne la somme de a et b."""
    return a + b

def soustraction(a: float, b: float) -> float:
    """Retourne la différence a - b."""
    return a - b

def multiplication(a: float, b: float) -> float:
    """Retourne le produit a * b."""
    return a * b

def division(a: float, b: float) -> float:
    """Retourne le quotient a / b. Gère la division par zéro."""
    if b == 0:
        # Levée d'une exception pour montrer la gestion d'erreurs
        raise ZeroDivisionError("Division par zéro impossible.")
    return a / b
def puissance(a: float, b: float) -> float:
    """Retourne a élevé à la puissance b."""
    return a ** b
def modulo(a: float, b: float) -> float:
    """Retourne le reste de la division de a par b. Gère le modulo par zéro."""
    if b == 0:
        raise ZeroDivisionError("Modulo par zéro impossible.")
    return a % b
def racine_carree(a: float) -> float:
    """Retourne la racine carrée de a. Gère les nombres négatifs."""
    if a < 0:
        raise ValueError("Racine carrée d'un nombre négatif impossible.")
    return a ** 0.5

# Utilitaire: lecture robuste d'un nombre
def lire_nombre(message: str) -> float:
    """Demande un nombre à l'utilisateur jusqu'à obtenir une saisie valide."""
    while True:
        texte = input(message).strip().replace(",", ".")
        try:
            return float(texte)
        except ValueError:
            print("Saisie invalide. Entrez un nombre (ex: 3, 4.2, -7).")

# Affichage du menu
def afficher_menu() -> None:
    print("\n=== Calculatrice - TP Python (Séance 1) ===")
    print("Choisissez une opération :")
    print("  1) Addition        (+)")
    print("  2) Soustraction    (-)")
    print("  3) Multiplication  (*)")
    print("  4) Division        (/)")
    print("  5) Puissance      (^)")
    print("  6) Modulo         (%)")
    print("  7) Racine carrée  (sqrt)")
    print("  8) Historique     (h)")
    print("  q) Quitter")

# Sélection de l'opération à partir du choix utilisateur
def obtenir_operation() -> str:
    """Retourne le symbole d'opération choisi: '+', '-', '*', '/', ou 'q'."""
    choix = input("Votre choix: ").strip().lower()
    if choix in ("1", "+"):
        return "+"
    if choix in ("2", "-"):
        return "-"
    if choix in ("3", "*"):
        return "*"
    if choix in ("4", "/"):
        return "/"
    if choix in ("5", "^"):
        return "^"
    if choix in ("6", "%"):
        return "%"
    if choix in ("7", "sqrt"):
        return "sqrt"
    if choix in ("8", "h"):
        print("\n=== Historique des opérations ===")
        if not historique:
            print("Aucune opération effectuée.")
        else:
            for op in historique:
                print(op)
        return ""  # signaler un choix non valide pour réafficher le menu
    if choix in ("q", "quit", "exit"):
        return "q"
    print("Choix invalide. Réessayez.")
    return ""  # signaler un choix non valide
# fonction qui faire les calcule en utilise  un dictionnaire d'opérations.  
def calculer(op: str, a: float, b: float) -> float:
    """Applique l'opération op sur a et b."""
    choix={
    "+": addition,
    "-": soustraction,
    "*": multiplication,
    "/": division,
    "^": puissance,
    "%": modulo
    }
    if op in choix:
        return choix[op](a, b)
    raise ValueError(f"Opération inconnue: {op}")

def main() -> None:
    # Boucle principale
    while True:
        afficher_menu()
        op = obtenir_operation()
        if op  == "sqrt":
            a = lire_nombre("Entrez le nombre: ")
            try:
                resultat = racine_carree(a)
                print(f"Résultat: sqrt({a}) = {resultat:.10g}")
                ajouter_historique(f"sqrt({a}) = {resultat:.10g}")
            except ValueError as e:
                print(f"Erreur: {e}")
               
        if op == "":
            continue  # mauvais choix, on ré-affiche le menu
        if op == "q":
            print("Au revoir.")
            break

        # Lecture des opérandes
        if op != "sqrt":
         a = lire_nombre("Entrez le premier nombre: ")
         b = lire_nombre("Entrez le second nombre: ")

        # Calcul + affichage du résultat avec gestion d'erreurs
        try:
             resultat = calculer(op, a, b)
            # Formatage: limite l'affichage à 10 décimales utiles
             print(f"Résultat: {a} {op} {b} = {resultat:.10g}")
             ajouter_historique(f"Résultat: {a} {op} {b} = {resultat:.10g}")
        except ZeroDivisionError as e:
            print(f"Erreur: {e}")
            ajouter_historique(f"Erreur: {e}")
        except Exception as e:
            print(f"Une erreur est survenue: {e}")
            ajouter_historique(f"Une erreur est survenue: {e}")

        # Option: demander si l'utilisateur veut continuer
        continuer = input("Continuer ? (o/n): ").strip().lower()
        if continuer not in ("o", "oui", "y", "yes", ""):
            print("Au revoir.")
            break



if __name__ == "__main__":
    main()