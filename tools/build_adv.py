import sys; sys.argv = sys.argv[:1]
import build_books as B
from content_adv import ADV
NOTE = ("<b>How to use this book.</b> Read Chapter 1 first: it has the story, the cast and a one-page timeline. Chapter 2 gives each class a reason to be at the river. "
        "Chapter 3 holds the five scenes in order, and Chapter 4 has scaling and tips. You need the Player's Handbook and the Game Master's Guide at the table.")
B.build("/tmp/pdfout/Spirit_Pressure_Adventure_Lantern_Night.pdf", ADV, "ADVENTURE", "Adventure", "THE LANTERN", "NIGHT", 58,
        "A one-shot for 3 to 5 players at level 5", "Festival, thieves, a sealed Hollow and a gentle villain", NOTE, False)
print("ok")
