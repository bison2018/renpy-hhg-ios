# init python:
#     import ctypes
#     import threading
#     import time

#     # 加载 C 库
#     _lib = ctypes.CDLL(None)
#     _lib.ios_get_result.restype = ctypes.c_char_p
#     _lib.ios_get_status.restype = ctypes.c_int

#     def translate_and_update(text, store_var="my_translated_text"):
#         """
#         单一入口函数：发起翻译并在后台自动更新变量
#         :param text: 要翻译的英文原文
#         :param store_var: 翻译完成后存入的 Ren'Py 变量名（字符串格式）
#         """
#         if not text:
#             return

#         # 1. 立即设置中间状态，让 UI 有反馈
#         setattr(store, store_var, "正在翻译...")
#         renpy.restart_interaction()

#         # 2. 调用 C 接口发起请求
#         _lib.ios_request_translate(text.encode('utf-8'))

#         # 3. 定义一个内部监控函数
#         def _monitor_thread():
#             # 持续查询 C 语言的状态，直到它不再是 1（翻译中）
#             timeout = 10.0 # 10秒超时保护
#             start_time = time.time()
            
#             while _lib.ios_get_status() == 1:
#                 time.sleep(0.1) # 每 100 毫秒查一次
#                 if time.time() - start_time > timeout:
#                     break
            
#             # 4. 拿到结果并回传给 Ren'Py
#             raw_res = _lib.ios_get_result()
#             final_text = raw_res.decode('utf-8') if raw_res else "翻译失败"
            
#             # 安全地更新 Ren'Py 全局变量
#             setattr(store, store_var, final_text)
            
#             # 【关键】通知 Ren'Py 界面该刷新了
#             renpy.restart_interaction()

#         # 5. 启动后台线程，不阻塞主流程
#         t = threading.Thread(target=_monitor_thread)
#         t.daemon = True # 随主程序一起退出
#         t.start()

# # --- 界面展示 ---
# default display_res = ""
# # screen edit_target_language():
# screen edit_target_language1():
#     # 每 0.5 秒查一次 C 语言那边的公告板
#     timer 0.5 repeat True action SetVariable("display_res", poll_result())
    
#     vbox:
#         align (0.5, 0.4)
#         text "翻译结果: [display_res]" size 40 color "#0f0"
#         textbutton "测试翻译 (The adventure begins)":
#             action Function(start_translate, "The adventure begins now!")
     
# label start:
#     show screen translation_test
#     "游戏已启动。点击按钮测试 iOS 原生翻译接口。"
#     return

screen edit_target_language():
    modal True
    zorder 500

    add Solid("#0008")  # 半透明黑色背景

    frame:
        xalign 0.5
        yalign 0.2
        xmaximum 500
        ymaximum 200
        padding (20,20)
        background Solid("#222222EE")

        vbox:
            spacing 15
            textbutton "save":
                xalign 0.9
                text_size 22
                text_color "#ff4444"
                background "#44444480"
                hover_background "#66666680"
                action Hide("edit_target_language")
            text "Enter Google Translate language code:" size 24 color "#00ffff"

            input:
                value VariableInputValue("target_input")
                length 10
                size 24
                xfill True

                # 当输入完成时调用
                changed Function(lambda v: (save_translation_config(None, v, None), renpy.hide_screen("edit_target_language")))

            null height 10

#            textbutton "Cancel":
#                text_size 22
#                text_color "#ff4444"
#                background "#44444480"
#                hover_background "#66666680"
#                action Hide("edit_target_language")

screen settings_menu():
    modal True
    zorder 300
    frame:
        background Solid("#22222280")  # 半透明黑色
        xalign 0.95
        yalign 0.05
        xmaximum 200
        yminimum 120
        has vbox spacing 10

        textbutton "Support Website":
            action OpenURL("http://gamingforever.win/")
            text_size 22
            text_color "#ffffff"

        textbutton "Privacy Policy":
            action OpenURL("http://gamingforever.win/privacy")
            text_size 22
            text_color "#ffffff"

        textbutton "Terms of Service":
            action OpenURL("http://gamingforever.win/terms")
            text_size 22
            text_color "#ffffff"

        textbutton "Close":
            action Hide("settings_menu")
            text_size 22
            text_color "#ff9999"
init python:
    style.overlay_button = Style(style.default)
    style.overlay_button.size = 35
    style.overlay_button.xpadding = 0
    style.overlay_button.ypadding = 0
    style.overlay_button.background = None          # 去掉背景
    style.overlay_button.hover_background = None    # 去掉悬停背景
#    style.overlay_button.focus_background = None    # 去掉选中背景
    style.overlay_button.insensitive_background = None
    style.overlay_button.xminimum = 0
    style.overlay_button.yminimum = 0

#init python:
#    import sys
#    sys.path.append("lib")  
init -1000 python:
    if renpy.variant("tablet"):
        # 这里是 iPad（大多数型号生效）
        config.screen_width = 2048
        config.screen_height = 1536
        # 可以加 debug 输出验证
#        renpy.notify("Detected as TABLET / iPad")
    else:
        # iPhone 或其他
        config.screen_width = 1280
        config.screen_height = 720
#        renpy.notify("Not TABLET")
#    config.gl_resize = True
#    config.adjust_view_size = True


screen loading_tip():
    modal True
    zorder 100

    add "#0008"  # 半透明黑色背景

    text "Loading...":
        size 50
        color "#ffffff"
        xalign 0.5
        yalign 0.5
        outlines [(16, "#000000", 0, 0)]

    text "First load may take more time,File needs one compilation":
        size 20
        color "#ffffff"
        xalign 0.5
        yalign 0.6
        outlines [(1, "#000000", 0, 0)]






    # 延时 3 秒后执行动作
    timer 0.01 action Function(_do_after_loading)

#init python:
#    def copy_default_font():
#        import shutil
#        src = renpy.loader.load("font/default.ttf")
#        dst = os.path.join(config.basedir, "documents", "default.ttf")
#
#        os.makedirs(os.path.dirname(dst), exist_ok=True)
#
#        with open(dst, "wb") as out:
#            shutil.copyfileobj(src, out)
#
## 然後在某個 label 執行一次
#label splashscreen:
#    $ copy_default_font()
#    jump start
# 在 init 或 python 块里定义这个函数

init python:
    import os
    import shutil
    import json
    import tempfile
    def _do_after_loading():
        renpy.store.selected_path = renpy.store.selected_path
        renpy.store.save_result_msg = save_path_to_local(os.path.basename(renpy.store.selected_path))
        renpy.store.abc = 1
        do_save_selected_path()
        renpy.restart_interaction()
    
    
    
    
    
    
    
#    
#        src_abs = renpy.loader.transfn("font/default.ttf")  # 這會給出像 /private/var/.../game/font/default.ttf 的絕對路徑
#        
        
        abcc=1
#        print(src_abs)
        if abcc==1:
            save_file = os.path.join(os.path.expanduser("~"), "Documents", "Saves", "cache", "save.json")
            
            
            docs_dir1 =  tempfile.gettempdir()
            
                 
    
            config_file = os.path.join(docs_dir1, "saved_path.txt")
            
        #    config_file = os.path.join(docs_dir, "saved_path.txt")
            if not os.path.exists(config_file):
                with open(config_file, "w") as f:
                    pass
            
            
#            print(config_file)
            content_name = open(config_file).read().strip() if os.path.exists(config_file) and os.path.getsize(config_file) > 0 else "0"

            if os.path.exists(save_file):
                with open(save_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
            else:
                data = {}

            font_name = data.get("font_name", "")
            
            
            
            
            
            
            
    
#        src_abs = renpy.loader.transfn("font/default.ttf")  # 這會給出像 /private/var/.../game/font/default.ttf 的絕對路徑
        
            # 只有有字体名才复制
            if font_name:

                filename = font_name + ".ttf"
#                filename="default.ttf"
                source_path = renpy.loader.transfn("font/"+filename)
#                print(source_path)
                # 目标路径
                target_dir = os.path.join(os.path.expanduser("~"), "Documents", "games",content_name,"game")
#                print(target_path)
#                if not os.path.exists(target_dir):
#                    os.makedirs(target_dir)

                target_path = os.path.join(target_dir, "font.ttf")
#                print(content_name)
#                # 存在源文件才复制（会覆盖旧 font.ttf）
                if content_name !="0":
                
                    if os.path.exists(target_dir):
                        shutil.copyfile(source_path, target_path)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
#        renpy.store.selected_path = renpy.store.selected_path  # 保留原选中路径

        renpy.reload_script()
        renpy.full_restart()
        renpy.jump("start")






init python:
    import os
    import tempfile
    import shutil

    def do_save_selected_path():
        if not store.selected_path:
            return ""

        # 临时目录或 renpy.config.savedir
        docs_dir = tempfile.gettempdir()
        if not os.path.exists(docs_dir):
            os.makedirs(docs_dir)


        # 复制为 saved_path.txt
        saved_path = os.path.join(docs_dir, "saved_path.txt")
        saved_path0 = os.path.join(docs_dir, "saved_path0.txt")
        shutil.copyfile(saved_path0, saved_path)

        # 返回路径（可选）
        store.save_result_msg = saved_path
        return saved_path
screen main_menu():
    tag menu
    add "#000"
    add Transform(
        "pic.jpg",
        xsize=config.screen_width,
        ysize=config.screen_height
    )

    # ===== 顶部右上角设置按钮 =====
    # ===== 顶部右上角设置按钮 =====
    frame:
        xalign 1.0
        yalign 0.05
        background None

        vbox:
            xalign 1.0
            spacing 10

            # ⚙ 设置按钮（上）
            textbutton "⚙":
                action Show("settings_menu")
                text_size 36
                text_color "#ffffff"
                background None
                hover_background None
                xpadding 0
                ypadding 0
                xminimum 0
                yminimum 0

            # ❓ 帮助按钮（下）
            textbutton "?":
                action OpenURL("http://gamingforever.win/help")
                xalign 0.5
                text_size 45
                text_color "#aaaaaa"
                background None
                hover_background None
                xpadding 0
                ypadding 0
                xminimum 0
                yminimum 0
    # ===== 游戏列表 =====
    vbox:
        xalign 0.5
        yalign 0.05
        xsize 0.9

        null height 20
        text "Games:" size 32 color "#ffff00"

        viewport:
            xalign 0.9
            ysize config.screen_height - 100
            draggable True
            mousewheel True
            xmaximum 1000
            xfill True

            vbox:
                xalign 0.5
                spacing 10

                if folder_names and folder_names[0].startswith("("):
                    text folder_names[0] size 28 color "#ff7777" xalign 0.5
                else:
                    for name in folder_names:
                        $ current_name = name
                        $ current_full = os.path.join(get_games_folder(), name)
                        $ bg_color = "#00aa00" if selected_path == current_full else None

                        textbutton current_name:
                            xalign 0.5
                            text_size 36
                            text_idle_color "#ffffff"
                            text_hover_color "#00ffcc"
                            background bg_color
                            action [
                                SetVariable("selected_path", current_full),
                                Function(renpy.restart_interaction)
                            ]

        null height 30

    # ===== START 按钮 =====
    hbox:
        align (0.9, 0.9)
        spacing 40

        textbutton "START":
            action Show("loading_tip")
            text_size 45
            text_color "#ccc"



# ===== 初始化 target_input, translation_mode, font_name =====
init python:
    import json
    import os

    # 初始化 store 变量
    if not hasattr(store, "target_input"):
        store.target_input = None
    if not hasattr(store, "translation_mode"):
        store.translation_mode = 0
    if not hasattr(store, "font_name"):
        store.font_name = "default"
    if not hasattr(store, "singel"):
        store.singel = 0

    # JSON 路径
    SAVE_DIR = os.path.join(os.path.expanduser("~"), "Documents","Saves","cache")
    SAVE_FILE = os.path.join(SAVE_DIR, "save.json")
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)

    # 读取或初始化 JSON
    def load_translation_config():
        if not os.path.exists(SAVE_FILE):
            data = {"open1":0, "target_lang":"de", "font_name":"default", "singel":1}
        else:
            try:
                with open(SAVE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
            except:
                data = {"open1":0, "target_lang":"ja", "font_name":"default"}

        # 确保字段存在
        if "open1" not in data:
            data["open1"] = 0
        if "target_lang" not in data:
            data["target_lang"] = "de"
        if "font_name" not in data:
            data["font_name"] = "default"
        if "singel" not in data:
            data["singel"] = 1
        store.translation_mode = data["open1"]
        store.singel = data["singel"]
         
# 只在 store.target_input 为空时填充
        if store.target_input is None:
            store.target_input = data.get("target_lang", "ja")
        store.font_name = data["font_name"]

        # 保存回去，保证文件存在
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    # 保存翻译/语言/字体
    def save_translation_config(open_value=None, target_lang_value=None, font_value=None, singel_value=None):
        data = {}
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
            except:
                data = {}

        if open_value is not None:
            data["open1"] = open_value
            store.translation_mode = open_value

        if target_lang_value is not None:
            data["target_lang"] = target_lang_value
            store.target_input = target_lang_value

        if font_value is not None:
            data["font_name"] = font_value
            store.font_name = font_value
        if singel_value is not None:
            data["singel"] = singel_value
            store.singel = singel_value

        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        renpy.notify("Settings saved")


# ===== 样式 =====
init python:
    style.translation_btn = Style(style.default)
    style.translation_btn.size = 24
    style.translation_btn.padding = (10,10)
    style.translation_btn.background = "#44444480"
    style.translation_btn.hover_background = "#66666680"

    style.translation_btn_selected = Style(style.translation_btn)
    style.translation_btn_selected.background = "#0066cc80"

    style.font_btn = Style(style.default)
    style.font_btn.size = 22
    style.font_btn.padding = (8,8)
    style.font_btn.background = "#44444480"
    style.font_btn.hover_background = "#66666680"

    style.font_btn_selected = Style(style.font_btn)
    style.font_btn_selected.background = "#22882280"
screen settings_menu():
    modal True
    zorder 300

    python:
        load_translation_config()  # 确保打开菜单时读取 JSON

    # 背景
    add Solid("#1a1a2eCC")

    frame:
        xalign 0.5
        yalign 0.5
        xmaximum config.screen_width*0.8
        ymaximum config.screen_height*0.85
        padding (30,30)
        background Solid("#222222EE")

        viewport:
            id "settings_viewport"
            draggable True
            mousewheel True
            ysize config.screen_height*0.75  # 可视区域高度
            xfill True


            vbox:
                spacing 20
                xalign 0.5
                 
                # Title
                text "⚙ Translation Settings" size 28 color "#ffffff" xalign 0.5

                # ===== Translation Mode =====
                text "Translation:" size 28 color "#00ffff"

                hbox:
                    spacing 15
                    $ btn1_style = "translation_btn_selected" if store.translation_mode==1 else "translation_btn"
                    textbutton "Translation On":
                        style btn1_style
                        action Function(save_translation_config, 1)
#                    $ btn2_style = "translation_btn_selected" if store.translation_mode==2 else "translation_btn"
#                    textbutton "Background":
#                        style btn2_style
#                        action Function(save_translation_config, 2)
                    $ btn3_style = "translation_btn_selected" if store.translation_mode==0 else "translation_btn"
                    textbutton "Translation Off":
                        style btn3_style
                        action Function(save_translation_config, 0)
#                text "Bilingual:" size 28 color "#00ffff"
                text "Realtime translation may slow reading due to network latency. " size 20 color "#cccccc"

                hbox:
                    spacing 15
                    text "Bilingual:" size 20 color "#00ffff"
                    $ b1 = "translation_btn_selected" if store.singel==0 else "translation_btn"
                    textbutton "Bilingual On":
                        style b1
                        action Function(save_translation_config, None, None, None, 0)

                    $ b2 = "translation_btn_selected" if store.singel==1 else "translation_btn"
                    textbutton "Bilingual Off":
                        style b2
                        action Function(save_translation_config, None, None, None, 1)
#                text "Realtime translation may slow reading due to network latency. " size 20 color "#cccccc"

                # ===== Target Language =====
#                text "Target Language:" size 28 color "#00ffff"
                hbox:
                    spacing 10
                    text "Language:" size 20 color "#00ffff"  # 前置文字

                    textbutton "    "+"[store.target_input if store.target_input else 'Set Language']"+"    ":
                        text_size 24
                        text_color "#ffffff"
                        background "#4444aa80"
                        hover_background "#6666ff"
                        xfill False
                        action Show("edit_target_language")
                hbox:
                    spacing 10
                    text "Enter the Google Translate language code, e.g.: Japanese = ja." size 20 color "#cccccc"


                    textbutton "Lookup Languages":
                        text_size 20
                        text_color "#ffffff"
                        background "#4444aa80"
                        hover_background "#6666ff"
                        xfill False
                        action OpenURL("https://docs.cloud.google.com/translate/docs/languages")

                
                
    #            null height 20

                # ===== Font Selection =====
                text "Font Setting:" size 28 color "#00ffff"

                hbox:
                    spacing 10
                    $ fonts = ["default","taiwan","korean","japanese","hindi","ukrainian","vietnamese","thai","arabic","Universal"]
                    for f in fonts:
                        $ f_style = "font_btn_selected" if store.font_name==f else "font_btn"
                        textbutton f:
                            style f_style
                            action Function(save_translation_config, None, None, f)

#                    # Manual button
#                    $ f_style = "font_btn_selected" if store.font_name=="" else "font_btn"
#                    textbutton "Manual":
#                        style f_style
#                        action Function(save_translation_config, None, None, "")

                # Download Fonts 单独换行
#                textbutton "Download Fonts":
#                    text_size 22
#                    text_color "#ffffff"
#                    background "#4444aa80"
#                    hover_background "#6666ff"
#                    xfill False
#                    action OpenURL("https://fonts.google.com/")

                text "If the font is incompatible, text may appear garbled. " size 20 color "#cccccc"

    #            null height 20

   
   


                # Support links
                hbox:
                    xalign 0.5
                    
                    spacing 15
                    textbutton "Support Website":
                        action OpenURL("http://gamingforever.win/")
                        text_size 20
                        text_color "#FF0000"
                    textbutton "Privacy Policy":
                        action OpenURL("http://gamingforever.win/privacy")
                        text_size 20
                        text_color "#FF0000"
                    textbutton "Terms of Service":
                        action OpenURL("http://gamingforever.win/terms")
                        text_size 20
                        text_color "#FF0000"

#                null height 10

                textbutton "Close":
                    action [Function(save_translation_config, None, store.target_input, None), Hide("settings_menu")]
                    text_size 28
                    text_color "#ff4444"
                    xalign 1.0






# ===== 按钮风格 =====
init python:
    style.overlay_button = Style(style.default)
    style.overlay_button.size = 35
    style.overlay_button.xpadding = 10
    style.overlay_button.ypadding = 5
    style.overlay_button.background = "#44444480"
    style.overlay_button.hover_background = "#66666680"
    style.overlay_button.xminimum = 50
    style.overlay_button.yminimum = 50
