"Onderstaande structuur bevat score/level behaald in het spel brickbreaker voor meerdere personen."

"Print de naam van de speler met de hoogste score. Op het moment is dit Jan."
"De code moet correct blijven werken, ook als er in de toekomst iemand anders een hogere score haalt."
"Je kan dit zelf testen door de scores in de datastructuur aan te passen."




brickbreaker = [
    {"speler": "Eva", "score": 1500, "level": 5},
    {"speler": "Jan", "score": 23000000, "level": 7},
    {"speler": "Lotte", "score": 18, "level": 6},
    {"speler": "Pieter", "score": 99900, "level": 3},
    {"speler": "Sofie", "score": 2000, "level": 7},
]

hoogste_score = 0
naam = ""

for speler in brickbreaker:
    if speler["score"] > hoogste_score:
        hoogste_score = speler["score"]
        naam = speler["speler"]

print(naam)