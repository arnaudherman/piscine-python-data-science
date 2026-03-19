import time
from datetime import datetime

timestamp = time.time()

formatted_timestamp = f"{timestamp:,.4f}"
scientific_notation = f"{timestamp:.2e}"

current_date = datetime.now()

formatted_date = current_date.strftime("%b %d %Y")

print(f"Seconds since January 1, 1970: {formatted_timestamp} or {scientific_notation} in scientific notation")
print(formatted_date)

# time.time = Retourne le nombre de secondes depuis le 1er janvier 1970 (timestamp Unix)
# datetime.now = Retourne la date et l'heure actuelles
# strftime = Convertit une date en chaîne de caractères formatée
