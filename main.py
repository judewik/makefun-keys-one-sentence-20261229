import os

SENTENCE = "Sorry, I hid under the takeout menus by the door because being carried everywhere for years earned me one evening as the only one in this house with a day off."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
