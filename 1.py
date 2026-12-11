def count_vowels_and_consonants(text: str) -> dict:
    unlilar = "aeiou"
    unli = 0
    undosh = 0

    for belgi in text.lower():
        if belgi.isalpha():
            if belgi in unlilar:
                unli += 1
            else:
                undosh += 1

    return {"unli": unli, "undosh": undosh}


print(count_vowels_and_consonants("Salom Dunyo!"))