from pathlib import Path
SENTENCE = "Sorry, I hid under the takeout menus by the door because being carried everywhere for years earned me one evening as the only one in this house with a day off."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(SENTENCE, encoding="utf-8")
