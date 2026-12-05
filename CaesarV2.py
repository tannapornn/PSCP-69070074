"""CaesarV2"""
def main():
    """CaesarV2"""
    text = input()

    common_words = ["what", "when", "why", "which", "this", "there", "where",
                    "the", "is", "am", "are", "you", "we", "they",
                    "he", "she", "it"]

    best_text = text
    best_score = -1

    for k in range(26):
        decoded = ""
        for ch in text:
            if "a" <= ch <= "z":
                decoded += chr((ord(ch) - ord("a") - k) % 26 + ord("a"))
            elif "A" <= ch <= "Z":
                decoded += chr((ord(ch) - ord("A") - k) % 26 + ord("A"))
            else:
                decoded += ch

        score = 0
        for word in decoded.lower().split():
            word = word.strip(".,!?;:\"'()")
            if word in common_words:
                score += 1

        if score > best_score:
            best_score = score
            best_text = decoded

    print(best_text)
main()
