words = [
    "apple", "book", "water", "house", "school",
    "friend", "food", "dog", "cat", "tree",
    "sun", "moon", "fire", "road", "child",
    "mother", "father", "hand", "eye", "day",
]

yoruba = {
    "apple": "ápù",
    "book": "ìwé",
    "water": "omi",
    "house": "ilé",
    "school": "ilé-ẹ̀kọ́",
    "friend": "ọ̀rẹ́",
    "food": "oúnjẹ",
    "dog": "ajá",
    "cat": "ológbò",
    "tree": "igi",
    "sun": "oòrùn",
    "moon": "òṣùpá",
    "fire": "iná",
    "road": "ọ̀nà",
    "child": "ọmọ",
    "mother": "ìyá",
    "father": "bàbá",
    "hand": "ọwọ́",
    "eye": "ojú",
    "day": "ọjọ́",
}

igbo = {
    "apple": "apụl",
    "book": "akwụkwọ",
    "water": "mmiri",
    "house": "ụlọ",
    "school": "ụlọ akwụkwọ",
    "friend": "enyi",
    "food": "nri",
    "dog": "nkịta",
    "cat": "pusi",
    "tree": "osisi",
    "sun": "anyanwụ",
    "moon": "ọnwa",
    "fire": "ọkụ",
    "road": "ụzọ",
    "child": "nwa",
    "mother": "nne",
    "father": "nna",
    "hand": "aka",
    "eye": "anya",
    "day": "ụbọchị",
}

margi = {
    "apple": "áfùl",
    "book": "kakadu",
    "water": "ʼimi",
    "house": "gida",
    "school": "makaranta",
    "friend": "mwal",
    "food": "abinci",
    "dog": "hya",
    "cat": "kyanwa",
    "tree": "wu",
    "sun": "bəci",
    "moon": "wata",
    "fire": "uʼu",
    "road": "hanya",
    "child": "zər",
    "mother": "məny",
    "father": "dəny",
    "hand": "tsi",
    "eye": "li",
    "day": "rana",
}

ibibio = {
    "apple": "apụl",
    "book": "nwed",
    "water": "mmọọn̄",
    "house": "ufọk",
    "school": "ụfọk nwed",
    "friend": "udọ",
    "food": "ndidia",
    "dog": "ewua",
    "cat": "abuusi",
    "tree": "eto",
    "sun": "utịn",
    "moon": "afịọn̄",
    "fire": "ikan̄",
    "road": "usʌn̄",
    "child": "ayịn",
    "mother": "eka",
    "father": "ete",
    "hand": "ubọk",
    "eye": "anyen",
    "day": "usen",
}

languages = {
    "yoruba": yoruba,
    "igbo": igbo,
    "margi": margi,
    "ibibio": ibibio,
}

print("Languages: Yoruba, Igbo, Margi, Ibibio")
choice = input("Select a language: ").strip().lower()

if choice not in languages:
    print("Invalid choice. Choose Yoruba, Igbo, Margi or Ibibio.")
else:
    for word in words:
        print(f"{word} -> {languages[choice][word]}")
