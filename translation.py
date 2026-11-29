"""Translation assignment: translate 20 English words into a chosen language."""

import sys

ENGLISH_WORDS = [
    "apple", "book", "water", "house", "school",
    "friend", "food", "dog", "cat", "tree",
    "sun", "moon", "fire", "road", "child",
    "mother", "father", "hand", "eye", "day",
]

DICTIONARIES = {
    "french": {
        "apple": "pomme", "book": "livre", "water": "eau", "house": "maison",
        "school": "école", "friend": "ami", "food": "nourriture", "dog": "chien",
        "cat": "chat", "tree": "arbre", "sun": "soleil", "moon": "lune",
        "fire": "feu", "road": "route", "child": "enfant", "mother": "mère",
        "father": "père", "hand": "main", "eye": "œil", "day": "jour",
    },
    "spanish": {
        "apple": "manzana", "book": "libro", "water": "agua", "house": "casa",
        "school": "escuela", "friend": "amigo", "food": "comida", "dog": "perro",
        "cat": "gato", "tree": "árbol", "sun": "sol", "moon": "luna",
        "fire": "fuego", "road": "camino", "child": "niño", "mother": "madre",
        "father": "padre", "hand": "mano", "eye": "ojo", "day": "día",
    },
    "german": {
        "apple": "Apfel", "book": "Buch", "water": "Wasser", "house": "Haus",
        "school": "Schule", "friend": "Freund", "food": "Essen", "dog": "Hund",
        "cat": "Katze", "tree": "Baum", "sun": "Sonne", "moon": "Mond",
        "fire": "Feuer", "road": "Straße", "child": "Kind", "mother": "Mutter",
        "father": "Vater", "hand": "Hand", "eye": "Auge", "day": "Tag",
    },
}


def translate(language):
    """Load the dictionary for `language` and return the 20 (english, word) pairs.

    Returns None when the language is not one of the loaded dictionaries.
    """
    dictionary = DICTIONARIES.get(language.strip().lower())
    if dictionary is None:
        return None
    return [(word, dictionary[word]) for word in ENGLISH_WORDS]


def main():
    print("Available languages:", ", ".join(name.title() for name in DICTIONARIES))
    choice = input("Select a language to translate to: ")
    translations = translate(choice)
    if translations is None:
        print(f"Invalid choice: {choice!r}. Select French, Spanish or German.")
        return 1
    for english, translated in translations:
        print(f"{english:>7} -> {translated}")
    return 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        assert len(ENGLISH_WORDS) == 20
        for language, dictionary in DICTIONARIES.items():
            assert set(dictionary) == set(ENGLISH_WORDS), language
            assert all(value.strip() for value in dictionary.values()), language
        print(f"OK: 20 words x {len(DICTIONARIES)} languages")
    else:
        sys.exit(main())
