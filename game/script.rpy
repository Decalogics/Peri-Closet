## Define a position for the base and items as a transform so if you need to change it
## later you only have to change this!
transform items:
    xalign 0.215
    yalign 0.53
    zoom 0.63


label start:

    ## This calls the dressup screen from screens.rpy
    show screen dressup
    while True:
        $ renpy.retain_after_load()
        $ renpy.pause()
    return