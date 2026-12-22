"""Import the dictionaries from room_values."""
from room_values import castle_rooms, keys, dialog, escape_rooms

"""Import python functions."""
import sys, subprocess, platform, time

def clear_screen() -> None:
    """Clear the terminal based on the player's system."""

    if platform.system() == "Windows":
        subprocess.run(["cls"], shell=True)
    else:
        subprocess.run(["clear"], shell=False)


def player_input(information, action: str) -> str:
    """Take an input from the player."""

    print(information)
    player_choice = input(f"\n{action}: ").strip().lower()

    if player_choice in ("exit", "quit"):
        sys.exit()

    return player_choice


def play_dialog(lines) -> None:
    """Play a location's dialog; accepts a string or a sequence of strings."""

    if isinstance(lines, str):
        lines = (lines,)

    for line in lines:
        player_input(line, "Continue?")
        clear_screen()


def waiting():
    loading_icons = ["|", "/", "\u2013", "\\"]

    for i in loading_icons * 2:
        sys.stdout.write(f"\r\033[K[{i}]")
        sys.stdout.flush()
        time.sleep(1)


class Player_Data:
    """Everything the player can currently see: inventory and exits."""

    def __init__(self, current_location, all_locations, current_inventory):
        self.current_location = current_location
        self.inventory = current_inventory
        self.available_locations = list(all_locations[current_location])

    def __str__(self) -> str:
        lines = []

        if self.inventory:
            lines.append(f"Inventory: {self.inventory}\n")

        lines.append(f"You are in the {self.current_location.capitalize()}\n")
        lines.append("All Available Locations")

        for number, place in enumerate(self.available_locations, start=1):
            lines.append(f"{number}. {place.capitalize()}")

        return "\n".join(lines)


class Location_Detection:
    """Turn the player's raw input into an available room, or None."""

    def __init__(self, current_location, all_locations, player_choice):
        self.player_choice = player_choice
        self.available_locations = list(all_locations[current_location])

    def resolve(self):
        if self.player_choice.isdigit():
            index = int(self.player_choice) - 1

            if 0 <= index < len(self.available_locations):
                self.player_choice = self.available_locations[index]

        if self.player_choice in self.available_locations:
            return self.player_choice

        return None


class Lock_and_Key:
    """Decide whether the player may enter a room and awards keys if available."""

    def __init__(self, current_location, all_locations, current_inventory, destination, keys):
        self.current_location = current_location
        self.all_locations = all_locations
        self.inventory = current_inventory
        self.destination = destination
        self.keys = keys

    def required_key(self):
        return self.all_locations[self.current_location].get(self.destination)

    def can_enter(self) -> bool:
        required = self.required_key()

        if required is not None and required not in self.inventory:
            clear_screen()
            player_input(
                f"{self.destination.capitalize()} is locked. You need the {required} key.",
                "Continue?",
            )
            return False

        return True

    def collect_key(self) -> None:
        found_key = self.keys.get(self.destination)

        if found_key is not None and found_key not in self.inventory:
            self.inventory.append(found_key)
            clear_screen()
            player_input(
                f"You have found the {found_key.capitalize()} Key!",
                "Continue?"
            )


def main(location_text: dict, keys: dict, dialog: dict, escape_rooms) -> None:
    """Call on classes and functions when invoked."""

    current_location = "bedroom"

    inventory = list()

    played_dialog = list()

    while True:
        clear_screen()

        if current_location in dialog and current_location not in played_dialog:
            play_dialog(dialog[current_location])
            played_dialog.append(current_location)

        if current_location in escape_rooms:
            clear_screen()

            if current_location == "cabinent":
                player_input(
                    "You have completed the game with everything you need!\n",
                    "Continue?"
                )
            else:
                print("You have completed the game, but have you forgotten something?")
                waiting()
                clear_screen()

            return None

        chooser = Location_Detection(
            current_location,
            location_text,
            player_input(Player_Data(current_location, location_text, inventory), "room"),
        )
        destination = chooser.resolve()

        if destination is None:
            clear_screen()
            player_input(
                f"{chooser.player_choice.capitalize()} is not an available location.",
                "Continue?",
            )
            continue

        door = Lock_and_Key(current_location, location_text, inventory, destination, keys)

        if not door.can_enter():
            continue

        door.collect_key()
        current_location = destination


"""Check the games status."""
if __name__ == "__main__":
    try:
        play_count = 0

        while True:
            main(castle_rooms, keys, dialog, escape_rooms)

            play_count += 1

            exit_choice = player_input(
                f"You played Castle Escape {play_count} times!",
                "Play again? [y/N]"
            ).lower().strip()

            if exit_choice != "y":
                clear_screen()
                print("Thank you for playing my command line interface escape game!")
                break

    except (SystemExit, KeyboardInterrupt):
        clear_screen()
        print("Thank you for playing my command line interface escape game!")

    except Exception:
        clear_screen()
        print("The game may have crashed.  If the crash is directly related to my own code feel free to contact me.")
        raise
