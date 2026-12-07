import sys

print(
    "Welcome to Bytelog Theme Generator!\nThis setup will guide you through the creation of your own theme.\n\nDo you want to continue? (y/n)"
)
choice = input()
if choice.lower() != "y":
    print("Setup will close.")
    sys.exit()

print("\nYou will get asked some questions now.\n")

name = ""
while name == "":
    name = input("How should the theme be called? ")
    if not name:
        print("You didn't enter a name!")

print(f"We will call the theme {name}!")

description = ""
while description == "":
    description = input("Describe the theme in one sentence: ")
    if not description:
        print("You didn't enter a description!")

print(f"This will be the description for the theme: {description}")

print(
    "Now we will define the colors. You can use normal language names, there is a big list with names and their escape codes!"
)

COLORS = {
    # --- CONTROL & FORMATTING ---
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "italic": "\033[3m",
    "underline": "\033[4m",
    "blink": "\033[5m",
    "invert": "\033[7m",
    "hidden": "\033[8m",
    "strikethrough": "\033[9m",
    # --- STANDARD 16 COLORS (Foreground) ---
    "black": "\033[30m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    # Bright / High-Intensity Variants
    "gray": "\033[90m",  # Bright Black
    "bright_red": "\033[91m",
    "bright_green": "\033[92m",
    "bright_yellow": "\033[93m",
    "bright_blue": "\033[94m",
    "bright_magenta": "\033[95m",
    "bright_cyan": "\033[96m",
    "bright_white": "\033[97m",
    # --- STANDARD 16 COLORS (Background) ---
    "bg_black": "\033[40m",
    "bg_red": "\033[41m",
    "bg_green": "\033[42m",
    "bg_yellow": "\033[43m",
    "bg_blue": "\033[44m",
    "bg_magenta": "\033[45m",
    "bg_cyan": "\033[46m",
    "bg_white": "\033[47m",
    "bg_gray": "\033[100m",
    "bg_bright_red": "\033[101m",
    "bg_bright_green": "\033[102m",
    "bg_bright_yellow": "\033[103m",
    "bg_bright_blue": "\033[104m",
    "bg_bright_magenta": "\033[105m",
    "bg_bright_cyan": "\033[106m",
    "bg_bright_white": "\033[107m",
    # --- EXTENDED PALETTE (256-Color Mode) ---
    # Reds & Pinks
    "dark_red": "\033[38;5;88m",
    "crimson": "\033[38;5;160m",
    "fire_red": "\033[38;5;196m",
    "coral": "\033[38;5;209m",
    "salmon": "\033[38;5;216m",
    "light_pink": "\033[38;5;218m",
    "pink": "\033[38;5;205m",
    "hot_pink": "\033[38;5;198m",
    "dusty_rose": "\033[38;5;175m",
    "burgundy": "\033[38;5;52m",
    # Oranges & Yellows
    "orange": "\033[38;5;208m",
    "dark_orange": "\033[38;5;166m",
    "light_orange": "\033[38;5;214m",
    "peach": "\033[38;5;223m",
    "gold": "\033[38;5;220m",
    "amber": "\033[38;5;178m",
    "lemon_yellow": "\033[38;5;226m",
    "pastel_yellow": "\033[38;5;229m",
    "mustard": "\033[38;5;142m",
    "khaki": "\033[38;5;185m",
    # Greens
    "dark_green": "\033[38;5;22m",
    "forest_green": "\033[38;5;28m",
    "emerald": "\033[38;5;35m",
    "lime": "\033[38;5;118m",
    "neon_green": "\033[38;5;46m",
    "mint": "\033[38;5;121m",
    "olive": "\033[38;5;100m",
    "moss": "\033[38;5;64m",
    "pastel_green": "\033[38;5;157m",
    # Blues & Teals
    "dark_blue": "\033[38;5;18m",
    "navy": "\033[38;5;17m",
    "royal_blue": "\033[38;5;27m",
    "sky_blue": "\033[38;5;117m",
    "ice_blue": "\033[38;5;159m",
    "azure": "\033[38;5;33m",
    "turquoise": "\033[38;5;44m",
    "teal": "\033[38;5;30m",
    "aquamarine": "\033[38;5;86m",
    # Purples & Violets
    "purple": "\033[38;5;129m",
    "violet": "\033[38;5;93m",
    "dark_purple": "\033[38;5;54m",
    "lilac": "\033[38;5;183m",
    "lavender": "\033[38;5;147m",
    "plum": "\033[38;5;96m",
    "indigo": "\033[38;5;55m",
    "orchid": "\033[38;5;170m",
    # Browns & Earth Tones
    "brown": "\033[38;5;94m",
    "dark_brown": "\033[38;5;52m",
    "light_brown": "\033[38;5;137m",
    "chocolate": "\033[38;5;130m",
    "rust": "\033[38;5;124m",
    "ochre": "\033[38;5;136m",
    "beige": "\033[38;5;224m",
    "sand": "\033[38;5;180m",
    # Grayscale
    "charcoal": "\033[38;5;236m",
    "dark_gray": "\033[38;5;240m",
    "medium_gray": "\033[38;5;245m",
    "silver": "\033[38;5;250m",
    "light_gray": "\033[38;5;252m",
}


used_colors = {
    "INFO": "",
    "DEBUG": "",
    "WARNING": "",
    "ERROR": "",
    "TIME": "",
    "NEUTRAL": "",
    "MESSAGE": "",
}

for color in used_colors:
    entered = ""
    while entered == "":
        entered = input(f"What color should this have? '{color}' ").lower()
        if entered in COLORS:
            used_colors[color] = COLORS[entered]
        else:
            print("Color not found, try another one.")
            entered = ""

completed = False
layout = ""
print(
    "\n\nNow we will create the layout!\nYou can add normal text 'text', a placeholder for data 'placeholder', delete the last x characters 'delete x' and end it 'end'."
)
while not completed:
    entered = input("Your next action: ")
    if entered == "text":
        layout += input("Type what text should be added to the layout here: ")
    elif entered.startswith("delete"):
        layout = layout[: -int(entered[7:])]
    elif entered == "placeholder":
        layout += (
            "{"
            + input(
                "Which placeholder should be added to the layout? 'message', 'file', 'line', 'timestamp'"
            )
            + "}"
        )
    elif entered == "end":
        break

file = f"""
[theme]
name = "{name}"
description = "{description}"

[colors]
INFO = "{used_colors["INFO"]}"
DEBUG = "{used_colors["DEBUG"]}"
ERROR = "{used_colors["ERROR"]}"
WARNING = "{used_colors["WARNING"]}"
TIME = "{used_colors["TIME"]}"
NEUTRAL = "{used_colors["NEUTRAL"]}"
MESSAGE = "{used_colors["MESSAGE"]}"

[format]
template = "{layout}"
"""

safe_filename = "".join(c if c.isalnum() else "_" for c in name.lower()).strip("_")
if not safe_filename:
    safe_filename = "custom_theme"
filename = f"{safe_filename}.toml"

with open(filename, "w", encoding="utf-8") as f:
    f.write(file.strip())

print(f"\nTheme successfully saved under '{filename}'!")
