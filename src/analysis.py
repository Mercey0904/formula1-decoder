# Safety car notes (2026 Malaysia):
# - The message that starts a safety car period says: In lap 9, Safety Car Deployed
# - The message that ends it says:  Safety Car in this lap
from data_loader import load_race

race = load_race(2026, 'Kuala Lumpur')
rc= race["race_control"]

sc=rc[rc["category"]=="SafetyCar"]
print(sc[["lap_number", "message"]])