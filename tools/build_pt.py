import sys; sys.argv = sys.argv[:1]
import build_books as B
from content_pt import PT
NOTE = ("<b>Optional and unofficial.</b> These two classes, Kidō Corps and Hakuda, are playtest material and are not part of the core game. Ask your Game Master before you use one. "
        "You need the Player's Handbook at the table: this book uses its rules for Kidō, RP and combat.")
B.build("/tmp/pdfout/Spirit_Pressure_Playtest_Classes.pdf", PT, "PLAYTEST", "Playtest", "PLAYTEST", "CLASSES", 58,
        "Two optional, unofficial classes: Kidō Corps and Hakuda", "Full Kidō casting and unarmed combat, still being tested", NOTE, False)
print("ok")
