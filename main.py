#### Fonction secondaire
'''
Le module determine si les mots dans la liste sont des palindromes
'''
import unicodedata

def ispalindrome(p):
    '''
    Verifie si le mot est un palindrome

    Args:
        p: une chaine de caractère

    Returns:
        un booléen indicant que 'p' est un palindrome
    '''
    # Nettoyer les phrases complexes en phrases simples
    # Normaliser les phrases pour retirer les accent
    normalized=unicodedata.normalize('NFD',p)
    p=''
    return p==p[::-1]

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
