define c = Character("Andrei")
define i = Character("Roby")
define p = Character("The Guys")
define a = Character("Placeholder")
define b = Character("Placeholder")
define d = Character("Johnny Kid")
define e = Character("Parfenie Costica - \"Directorul\"")

image parfenie speaking:
    "parfenie speaking.png"
    zoom 2

label start:

    play music missionimpossibaby
    scene scoala ion
    show parfenie looking

    e "Unde vă duceți voi, măi băjeți?!"
    e "Nu vedeți că ninge afară, luați-vă o căciulă pe cap și o geacă mai groasă!"
    
    show parfenie at left
    show johnny kid at right 
    with fade

    d "Dar noi ne ducem să luăm o înghețată..."
    hide parfenie 
    hide johnny 
    with dissolve

    "Parfenie Costică se supără și urcă pe scenă"
    jump scena

    return

label scena:
    play music ap fadeout .5
    scene scena
    show parfenie speaking
    "Parfenie Costică vă cântă despre ascultarea de părinți..."
    menu:
        "Oprește!":
            return
        "Ia de la început!":
            jump start
    return
