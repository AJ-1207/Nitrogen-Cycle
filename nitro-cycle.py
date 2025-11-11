import time
import colorama


from colorama import Fore, Style
print(Fore.GREEN + "You are now in the soil." + Style.RESET_ALL)

import sys
def slow_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Game info and values
locations = {
    "atmosphere": ["fixation"],
    "soil": ["nitrification", "assimilation", "denitrification"],
    "plants": ["consumption", "decomposition"],
    "animals": ["decomposition"]
}

processes = {
    "fixation": ("soil", "Bacteria convert nitrogen gas into ammonia."),
    "nitrification": ("soil", "Bacteria convert ammonia into nitrate."),
    "assimilation": ("plants", "Plants absorb nitrate to make proteins."),
    "consumption": ("animals", "Animals eat plants and absorb nitrogen."),
    "decomposition": ("soil", "Decomposers break down dead matter, releasing nitrogen."),
    "denitrification": ("atmosphere", "Bacteria convert nitrate back into nitrogen gas.")
}

current_location = "atmosphere"
visited = set()

# --- GAME INTRO ---
slow_print("🌿 Welcome to 'The Journey of a Nitrogen Atom'! 🌿")
slow_print("You are a nitrogen molecule floating in the atmosphere...")
time.sleep(1.5)

# --- GAME LOOP ---
while True:
    slow_print(f"\n📍 Current location: {current_location.capitalize()}")
    visited.add(current_location)

    possible_processes = locations[current_location]
    slow_print("Possible processes:")
    for i, process in enumerate(possible_processes, 1):
        slow_print(f"  {i}. {process.capitalize()} - {processes[process][1]}")

    # Player chooses process
    choice = input("\nChoose a process number (or type 'exit'): ").strip().lower()
    if choice == 'exit':
        slow_print("Thanks for playing! 👋")
        break

    if not choice.isdigit() or int(choice) not in range(1, len(possible_processes) + 1):
        slow_print("⚠️ Invalid choice, try again.")
        continue

    selected_process = possible_processes[int(choice) - 1]
    new_location = processes[selected_process][0]

    slow_print(f"\n🔄 Undergoing {selected_process.capitalize()}...")
    time.sleep(1)
    slow_print(f"✨ {processes[selected_process][1]}")
    time.sleep(1.2)
    current_location = new_location

    # Check if full cycle is done
    if visited == {"atmosphere", "soil", "plants", "animals"} and current_location == "atmosphere":
        slow_print("\n🎉 You’ve completed a full nitrogen cycle! Congratulations! 🎉")
        break

