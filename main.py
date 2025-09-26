#### Fonction secondaire
'''
Le module determine si les mots dans la liste sont des palindromes
'''
import unicodedata
import re

def ispalindrome(p):
    '''
    Verifie si le mot est un palindrome

    Args:
        p: une chaine de caractère

    Returns:
        un booléen indicant que 'p' est un palindrome
    '''
    # Nettoyer les phrases complexes en phrases simples
    # Retirer les accent
    normalized=unicodedata.normalize('NFD',p)
    clean= ''.join(
        c.lower() for c in normalized
        if unicodedata.category(c) != 'Mn' and (c.isalnum() or c.isspace())
        )
    clean = re.sub(r'\s+', '', clean)
    return clean==clean[::-1]

#### Fonction principale
def main():
    '''
    Fonction principal qui verifie que chaque mot de la liste est un palindrome
    '''
    # vos appels à la fonction secondaire ici
    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        if ispalindrome(s):
            print(s,"est un palindrome")
        else:
            print(s,"n'est pas un palindrome")
if __name__ == "__main__":
    main()
