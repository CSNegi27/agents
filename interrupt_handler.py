# interrupt_handler.py

IGNORED_FILLERS = ["uh", "umm", "hmm", "haan"]

def classify_user_input(text):
    text = text.lower().strip()
    tokens = text.split()

    # True if every word is a filler
    only_fillers = all(t in IGNORED_FILLERS for t in tokens)

    # True if any valid interruption command is present
    commands = ["stop", "wait", "no", "hold", "hold on"]
    contains_command = any(cmd in tokens for cmd in commands)

    if only_fillers:
        return "IGNORED_FILLER"

    if contains_command:
        return "INTERRUPTION"

    return "NORMAL_SPEECH"


# Example demo logs
samples = [
    "umm",
    "uh hmm",
    "wait stop",
    "umm okay stop",
    "hmm",
    "stop speaking"
]

for s in samples:
    result = classify_user_input(s)
    print(f"[{result}] → '{s}'")
