# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define c = Character("Andrei")
define i = Character("Roby")
define p = Character("The Guys")
define a = Character("Placeholder")
define b = Character("Placeholder")
define d = Character("Johnny Kid")
define e = Character("Parfenie Costica - \"Directorul\"")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene scoala ion

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show parfenie looking

    # These display lines of dialogue.

    e "Unde vă duceți voi, măi băjeți?!"

    e "Nu vedeți că ninge afară, luați-vă o căciulă pe cap și o geacă mai groasă!"

    # This ends the game.

    hide parfenie

    show johnny kid

    d "Dar noi ne ducem să luăm o înghețată..."

    "To be continued..."

    "Please make a donation, it means a lot!!! Thank youuuuu!"

    return
