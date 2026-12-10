################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"


    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Save") action ShowMenu('save')
            textbutton _("Load") action ShowMenu('load')
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()

## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Start") action Start()

        else:

            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")

style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    add gui.main_menu_background

    ## This empty frame darkens the main menu.
    frame:
        style "main_menu_frame"

    ## The use statement includes another screen inside this one. The actual
    ## contents of the main menu are in the navigation screen.
    use navigation

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid".
## This screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation section.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Return"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size 75
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")

            ## gui.about is usually set in options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):

        fixed:

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    ## range(1, 10) gives the numbers from 1 to 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Upload Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Download Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences



screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()

style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900

style text:
    size 45                ## Changes text size
    color "#fff"           ## Changes text color
    hover_color "#6ba0e3"  ## Changes text hover color
    outlines [ (2, "#0049a8", 0, 0) ] ## Adds an outline the text

## ORIGINAL SCREENS
## Define each of the variables you use later
default current_hat_number = 0
default current_outerwear_number = 0
default current_top_number = 0
default current_undertop_number = 0
default current_bottom_number = 0
default current_sockleft_number = 0
default current_sockright_number = 0
default current_accessories_number = 0
default current_clothing = "None"

init python:
    def next_item(current, total, step, skip=0):
        if total <= 0:
            return 0
        if total == 1 and skip == 1:
            return 0

        nextNumber = ((current - 1 + step) % total) + 1
        if nextNumber == skip:
            nextNumber = ((nextNumber - 1 + step) % total) + 1
        return nextNumber

    base = ["Peri","base.png","None","Pericat Original", "Peri is an angel!~", 0]
    ## FORMAT FOR ITEM CREATION:
    ## ["name","filename.png","Closure","Source","AdditionalNotes",Rarity,Layer,Multi-Sock (boolean)    
    hat1 = ["Jellyfish Hat", "hat1.png", "None", "Pericat Original", None,1,1,]

    outerwear1 = ["Blue Sweater", "outerwear1.png", "None", "Pericat Original", None,1,6]
    outerwear1 = ["Pumpkin Hoodie", "outerwear2.png", "Velcro", "Melody Panic Creations", "Originally made for Mirror Mi",1,6]
    outerwear1 = ["Arm Warmers", "outerwear3.png", "None", "Modified Mirror Mi \"Luna Skye\" Base", "Hard to pull over hands",1,1,]

    top1 = ["Black Mesh Top", "top1.png", "Velcro on back (full length)", "Melody Panic Creations", None,1,3]
    top2 = ["White Lace Top", "top2.png", "Snap on back", "Pericat Original", "Often slides out of alignment due to loose chest connection.",1,3]
    top3 = ["White Strapless Top", "top3.png", "Velcro on back (full length)", "Huonghandmadedoll", None,1,3]
    top4 = ["Black Bodysuit", "top4.png", "Velcro on back", "Melody Panic Creations", "Fabric on backside occasionally sticks to the velcro.",1,1]

    bottom1 = ["Denim Shorts w/ Lace", "bottom1.png", "Velcro on back", "Modified Full jeans from Huonghandmadedoll", "Beware of doll's feet snagging the lace trim.",1,4]
    bottom2 = ["Black Shorts", "bottom2.png", "None", "Pericat Original", None,1,4]
    bottom3 = ["Pink Fluffy Pants", "bottom3.png", "None, Elastic Waistband", "Mattel - Barbie Cutie Reveal Pink Lamb", None,1,4]
    bottom4 = ["White Shorts with Lace", "bottom4.png", "None", "Pericat Original", "Low-waisted, so be careful pulling the shorts up too much! The folded hem is not sewn and needs adjustment each time it is put on.",1,1,]

    sockleft1 = ["Blue-Triped OTK Sock", "sockleft1.png", "None", "Pericat Original", "Visible Cuff Folded Outward.\nNOT A PAIR.", 1, False]
    sockleft2 = ["White Thigh-High Sock", "sockleft2.png", "None", "Pericat Original", "NOT A PAIR.", 1, False]
    sockleft3 = ["White Ankle Sock", "sockleft3.png", "None", "Pericat Original", None, 1, True]

    sockright1 = ["Blue-Triped OTK Sock", "sockright1.png", "None", "Pericat Original", "NOT A PAIR.", 1, False]
    sockright2 = ["White Thigh-High Sock", "sockright2.png", "None", "Pericat Original", "NOT A PAIR.", 1, False]
    sockright3 = ["White Ankle Sock", "sockright3.png", "None", "Pericat Original", None, 1, True]

    accessories1 = ["Pronoun Badge", "accessories1.png", "Lobster Clasp", "Pericat Original", None,1,7]
    accessories2 = ["Body Chains", "accessories2.png", "Lobster Clasp", "Pericat Original", "Extremely difficult to put on",1,5]
    accessories3 = ["Leg Warmers", "accessories3.png", "None", "Pericat Original", None,1,5]

    hat = [hat1]
    outerwear = [outerwear1]
    top = [top1, top2, top3, top4]
    undertop = top
    bottom = [bottom1, bottom2, bottom3, bottom4]
    sockleft = [sockleft1, sockleft2, sockleft3]
    sockright = [sockright1, sockright2, sockright3]
    accessories = [accessories1, accessories2]

    # Changed from list variables to string names so f-strings work
    ItemsList = ["hat", "outerwear", "top", "undertop", "bottom", "sockleft", "sockright", "accessories"]

    hat_count = len(hat)
    outerwear_count = len(outerwear)
    top_count = len(top)
    undertop_count = len(top)
    bottom_count = len(bottom)
    sockleft_count = len(sockleft)
    sockright_count = len(sockright)
    accessories_count = len(accessories)

    def get_clothes_layers():
        equipped = [base]
        # Create a list of tuples (basically lists inside lists) containing the clothing category and the current number for that category
        slots = [
            (hat, current_hat_number),
            (outerwear, current_outerwear_number),
            (top, current_top_number),
            (undertop, current_undertop_number),
            (bottom, current_bottom_number),
            (sockleft, current_sockleft_number),
            (sockright, current_sockright_number),
            (accessories, current_accessories_number),
        ]

        # Takes in the values of slots and renames them as "category_list" and "current_num" for ease of reference. Repeats all code inside this block for each item in the slots list.
        for category_list, current_num in slots:
        #Checks for each item in slots if current_(clothing)_number is not 0 (meaning nothing on) and less than or equal to the length of the category list
            if current_num > 0 and current_num <= len(category_list):
        # Tack it onto the end of the equipped list.
                equipped.append(category_list[current_num - 1])
        # Sorts the equipped list by the layer number of the item index.
        return sorted(equipped, key=lambda item: item[5])

    def reset_clothes(listOfItems):
        for currentItem in listOfItems:
            setattr(store, f"current_{currentItem}_number", 0)
    
    def random_clothes(listOfItems):
        for currentClothes in listOfItems:
            currentVar = f"current_{currentClothes}_number"
            rarityMultiplier = getattr(store, f"currentClothes{currentVar}"[6])
            currentClothes[currentVar]
            currentVal = getattr(store, currentVar)
            countVal = getattr(store, f"{currentClothes}_count")
            match currentClothes:
                case "hat" | "outerwear" | "undertop" | "sockLeft" | "sockRight" | "accessories": 
                    minValue = 0
                case "top" "bottom":
                    minValue = 1            
            setattr(store, currentVar, renpy.random.randint(minValue, countVal))
#Create dressup screen
screen dressup():
    #imma be real i dont know how style_prefix works lol
    style_prefix "text"
    #Add the dressup background. Note that renpy does not necessarily need to know the path to the image if it is in the images folder. Just the name will do.
    add "dressup bg"

    # Create a variable named "clothingButton" that runs code for each item in ItemsList 
    for clothingButton in ItemsList:
        # Define variables for ease of reference.
        #The  
        $ currentVar = f"current_{clothingButton}_number"
        $ currentVal = getattr(store, currentVar)
        $ countVal = getattr(store, f"{clothingButton}_count")
        $ currentyalign = 0.12 + (ItemsList.index(clothingButton) * 0.091)

        textbutton "<-":
            action [
                SetVariable(currentVar, next_item(currentVal, countVal, -1)),
                SetVariable("current_clothing", clothingButton)
            ]
            sensitive (countVal > 0)
            xcenter 0.6 yalign currentyalign

        text "[clothingButton.title()]" xcenter 0.7 yalign currentyalign size 50

        textbutton "->":
            action [
                SetVariable(currentVar, next_item(currentVal, countVal, 1)),
                SetVariable("current_clothing", clothingButton)
            ]
            sensitive (countVal > 0)
            xcenter 0.8 yalign currentyalign

        textbutton "X":
            action [
                SetVariable(currentVar, 0),
                SetVariable("current_clothing", "None")
            ]
            xcenter 0.84 yalign currentyalign text_size 55
    textbutton "Swap\nTops!":
        action [
            SetVariable("current_top_number", current_undertop_number), SetVariable("current_undertop_number", current_top_number)
        ]
        xcenter 0.9 ycenter 0.355 text_size 40

    
    for item in get_clothes_layers():
        add item[1] at items
    textbutton "Clear\nSelection" action Function(reset_clothes, ItemsList) xcenter 0.125 yalign 0.075 text_size 55 text_textalign 0.5
    textbutton "Randomize!" action Function(random_clothes, ItemsList) xcenter 0.125 ycenter 0.25 text_size 55
    textbutton "Done!" action ShowMenu("done") xcenter 0.7 yalign 0.9 text_size 72
    textbutton "Save" action ShowMenu("save") xcenter 0.9 yalign 0.9 text_size 60
    textbutton "Load" action ShowMenu("load") xcenter 0.9 yalign 0.98 text_size 60