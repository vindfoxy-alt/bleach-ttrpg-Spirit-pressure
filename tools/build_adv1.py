import sys; sys.argv = sys.argv[:1]
import build_books as B
from content_adv1 import ADV1
NOTE = ("<b>How to use this book.</b> Read Chapter 1 first: it has the story, the cast and a one-page timeline. Chapter 2 helps you prepare and has a short list of what to teach when. "
        "Chapter 3 holds the scenes in order, including the level up break, and Chapter 4 has scaling and tips. You need the Player's Handbook and the Game Master's Guide at the table.")
B.build("/tmp/pdfout/Spirit_Pressure_Adventure_Last_Train.pdf", ADV1, "ADVENTURE", "Adventure", "THE LAST", "TRAIN", 58,
        "A first adventure for 3 to 5 players, levels 1 to 2", "A ghost conductor, a lost watch and a hungry Hollow", NOTE, False)
print("ok")
