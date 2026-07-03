PLACEMENT_SENDERS = [
    "pesuplacements@pes.edu",
    "Animeshgiri@pes.edu"
]

AFTER_DATE = "2026/06/01"

DATABASE = "data/tracker.db"

OLLAMA_MODEL = "llama3.2"

PLACEMENT_QUERY = (
    '(from:pesuplacements@pes.edu '
    'OR from:Animeshgiri@pes.edu) '
    'after:2026/06/01'
)