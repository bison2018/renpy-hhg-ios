
default extracting_percent = 0
default extracting = False
default extracting_text = "..."
screen extracting_screen():

    if extracting:

        zorder 999

        add Solid("#0008")

        frame:
            xalign 0.5
            yalign 0.5
            padding (40, 30)
            background None

            vbox:
                spacing 20
                xalign 0.5

                text "Working..." size 30 xalign 0.5
                text extracting_text size 22 xalign 0.5

                # 进度条
                bar value extracting_percent range 100 xmaximum 400

                text "[extracting_percent]%" size 18 xalign 0.5
       
init python:
    import os
    import zipfile
    import shutil

    # docs_dir1 = os.path.join(os.path.expanduser("~"), "Documents", "games")

    def ui_update(text=None, percent=None):
        if text is not None:
            store.extracting_text = text
        if percent is not None:
            store.extracting_percent = percent
        renpy.restart_interaction()

    def safe_delete(path):
        try:
            os.remove(path)
            renpy.notify("Delete: " + os.path.basename(path))
        except Exception as e:
            renpy.log("fail delete: %s" % e)

    def remove_x_prefix(path):
        for root, dirs, files in os.walk(path, topdown=False):
            for name in files:
                if name.startswith("x-"):
                    old = os.path.join(root, name)
                    new = os.path.join(root, name[2:])
                    if not os.path.exists(new):
                        os.rename(old, new)

            for name in dirs:
                if name.startswith("x-"):
                    old = os.path.join(root, name)
                    new = os.path.join(root, name[2:])
                    if not os.path.exists(new):
                        os.rename(old, new)

    def process_docs_dir():
        # print("log")
        docs_dir1 = os.path.join(os.path.expanduser("~"), "Documents", "games")

        if not os.path.exists(docs_dir1):
            # print("return")
            return

        base_out = docs_dir1

        files = [f for f in os.listdir(docs_dir1)
                 if os.path.isfile(os.path.join(docs_dir1, f))]

        total = len(files)
        print("return",total)
        if total == 0:
            return

        store.extracting = True
        store.extracting_percent = 0
        renpy.show_screen("extracting_screen")
        renpy.restart_interaction()

        for i, fname in enumerate(files):
            fpath = os.path.join(docs_dir1, fname)

            percent = int((i / total) * 100)
            ui_update("work: " + fname, percent)

            success = False  # 🔥 标记是否成功

            # ===== ZIP =====
            if fname.lower().endswith(".zip"):
                try:
                    with zipfile.ZipFile(fpath, 'r') as z:
                        for j, m in enumerate(z.namelist()):
                            target = os.path.join(base_out, m)

                            if os.path.exists(target):
                                continue

                            z.extract(m, base_out)

                            if j % 20 == 0:
                                renpy.pause(0)

                    success = True  # ✅ 成功

                except Exception as e:
                    renpy.log("ZIP fail: %s" % e)

            # ===== APK =====
            elif fname.lower().endswith(".apk"):
                try:
                    apk_name = os.path.splitext(fname)[0] 
                    out_dir = os.path.join(base_out, apk_name)+"/game"

                    if not os.path.exists(out_dir):
                        os.makedirs(out_dir)

                    with zipfile.ZipFile(fpath, 'r') as z:
                        members = [m for m in z.namelist()
                                   if m.startswith("assets/x-game/")]

                        for j, m in enumerate(members):
                            rel_path = m[len("assets/x-game/"):]
                            if not rel_path:
                                continue

                            target_path = os.path.join(out_dir, rel_path)

                            if os.path.exists(target_path):
                                continue

                            if m.endswith("/"):
                                os.makedirs(target_path, exist_ok=True)
                            else:
                                os.makedirs(os.path.dirname(target_path), exist_ok=True)
                                with z.open(m) as src, open(target_path, "wb") as dst:
                                    shutil.copyfileobj(src, dst)

                            if j % 20 == 0:
                                renpy.pause(0)

                    remove_x_prefix(out_dir)
                    success = True  # ✅ 成功

                except Exception as e:
                    renpy.log("APK fail: %s" % e)

            # 🔥 解压成功才删除
            if success:
                ui_update("delete: " + fname, percent)
                safe_delete(fpath)

        ui_update("done", 100)

        renpy.pause(0.3)

        store.extracting = False
        renpy.hide_screen("extracting_screen")
        renpy.restart_interaction()

define config.main_menu = None
default abc = 0
label before_main_menu:
#    $print(config.basedir,"===renpy_base==========")
    if abc>=2:
            jump  splashscreen
    if abc==0:
        jump bg          # 改成你原来的标签名，比如 bg
    return
init python:
    import os
    docs_dir = os.path.join(os.path.expanduser("~"), "Documents")
    def get_games_folder():
        # 获取基础目录下的 games 文件夹
        return os.path.abspath(os.path.join(docs_dir, "games"))

    def get_folder_names():
        path = get_games_folder()
        if not os.path.exists(path):
            try: os.makedirs(path)
            except: pass
            
        if not os.path.isdir(path):
            return ["(path is not a directory)"]
        
        try:
            names = [n for n in os.listdir(path) if os.path.isdir(os.path.join(path, n))]
            names.sort(key=str.lower)
            return names if names else ["Games folder is empty\n\nPlease open the Files app and put your RenPy project (Unzip folder,PC.zip and Android.apk) into:Renpy HHG->Games.\nMake sure your project has the correct file structure: GameName/game.Supports all projects that can run on RenPy 8.4 SDK.\nFor .rpa files, please place them in GameName/game."]
        except Exception as e:
            return [f"(error: {str(e)})"]

    def save_path_to_local(folder_name):
        import os
        import tempfile
        import shutil
        # --- 拦截：如果名字为空，不进行任何操作 ---
        if not folder_name:
            return ""

        # 定位 iOS 的 Documents 目录
        docs_dir = tempfile.gettempdir()
        if not os.path.exists(docs_dir):
            os.makedirs(docs_dir)
            
        save_file_path = os.path.join(docs_dir, "saved_path0.txt")
        try:
            # 修改：写入传入的参数 folder_name
            with open(save_file_path, "w") as f:
                f.write(str(os.path.basename(selected_path.rstrip("/\\"))))
            return os.path.abspath(save_file_path)
        except Exception as e:
            return f"Save Failed: {str(e)}"

# 定义变量
default folder_names = ""
default selected_path = ""
default save_result_msg = ""


label bg:
    $ process_docs_dir()
    $ folder_names = get_folder_names()
    
    if abc==0:
        
        # $ process_docs_dir()
        call screen main_menu
    else:
        # screen 不存在时，直接跳过
        pass

#    call screen folder_list_screen
    return

