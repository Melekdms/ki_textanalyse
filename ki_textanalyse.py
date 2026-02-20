# KI-Textanalyse-Tool

from collections import Counter

print("Willkommen zum KI-Textanalyse-Tool!")

# Nutzer gibt Text ein
text = input("Bitte gib einen Text ein: ")

# Alles in Kleinbuchstaben, Satzzeichen entfernen
text_clean = ''.join(c.lower() if c.isalnum() or c.isspace() else ' ' for c in text)
worte = text_clean.split()

# Statistiken
anzahl_worte = len(worte)
durchschnitt_laenge = sum(len(w) for w in worte) / max(anzahl_worte, 1)

# Häufigste Wörter
haeufigkeit = Counter(worte)
top3 = haeufigkeit.most_common(3)

# Ausgabe
print("\n--- Analyse Ergebnis ---")
print(f"Anzahl der Wörter: {anzahl_worte}")
print(f"Durchschnittliche Wortlänge: {durchschnitt_laenge:.1f} Zeichen")
print("Top 3 häufigste Wörter:")
for wort, anzahl in top3:
	print(f"- {wort}: {anzahl} Mal")
