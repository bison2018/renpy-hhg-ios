# shared/folder_screen.rpy

init python:
    # 如果你的函數還在 main.py 或其他地方，繼續匯入
    from __main__ import get_games_folder, get_folder_names, save_path_to_local
    # 或如果你之後移到這裡，就不用這行

default folder_names = ""
default selected_path = ""
default save_result_msg = ""

screen folder_list_screen():
    tag menu
    add "#000"

    vbox:
        xalign 0.5 yalign 0.05 spacing 15
        xsize 0.9

        text "Checking Directory:" size 18 color "#888" xalign 0.5
        text "[get_games_folder()]" size 16 color "#666" xalign 0.5

        null height 20
        text "Results (Click to Save Name):" size 32 color "#fff" xalign 0.5

        vbox:
            xalign 0.5
            spacing 10

            if folder_names and folder_names[0].startswith("("):
                text folder_names[0] size 28 color "#ff7777" xalign 0.5
            else:
                for name in folder_names:
                    $ current_name = name
                    $ current_full = os.path.join(get_games_folder(), name)

                    textbutton current_name:
                        xalign 0.5
                        text_size 36
                        text_idle_color "#ffffff"
                        text_hover_color "#00ffcc"
                        action [
                            SetVariable("selected_path", current_full),
                            SetVariable("save_result_msg", save_path_to_local(current_name)),
                            Function(renpy.restart_interaction)
                        ]

        null height 30

        if selected_path:
            frame:
                background "#111"
                padding (20, 15)
                xalign 0.5
                xsize 0.95
                vbox:
                    spacing 5
                    text "Selected Folder Name:" size 18 color "#aaa"
                    text "[selected_path]" size 22 color "#00ffcc" layout "subtitle"

                    null height 10

                    if save_result_msg:
                        text "✅ Folder name saved to Documents!" size 18 color "#00ff00"
                        text "File Path: [save_result_msg]" size 16 color "#ffffff" italic True layout "subtitle"

    hbox:
        align (0.5, 0.95)
        spacing 40
        textbutton "Restart":
            action FullRestart()  # 推薦用這個簡單重啟
            text_size 24
            text_color "#ccc"
