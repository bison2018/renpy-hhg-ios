from __future__ import print_function, absolute_import

import os
import sys
import warnings
import time
import tempfile
import shutil
import zipfile

import json

external_game_path1 = None
# --- 定制化的路径函数 ---
def path_to_gamedir(basedir, name):
    docs_dir = os.path.join(os.path.expanduser("~"), "Documents")
    docs_dir1 =  tempfile.gettempdir()
    
    config_file = os.path.join(docs_dir1, "saved_path.txt")
    if not os.path.exists(config_file):
        with open(config_file, "w") as f:
            pass
    
    gamedir = None
    # 初始化读取内容变量，默认为 "0"
    
    
    content_name = open(config_file).read().strip() if os.path.exists(config_file) and os.path.getsize(config_file) > 0 else "0"

    if os.path.exists(config_file):
        # 使用 "w" 模式打开文件，这会自动抹除文件原有的所有内容
        with open(config_file, 'w') as f:
            pass # 什么都不写，直接关闭
#
#    script_dir = os.path.dirname(os.path.abspath(__file__))
#    
#    save_path = os.path.join(os.path.expanduser("~"), "Documents","Saves","cache","save.json")
#
#    if os.path.exists(save_path):
#        with open(save_path, "r", encoding="utf-8") as f:
#            data = json.load(f)
#    else:
#        data = {"font_name": "default"}
#
#    # 取出字体名
#    font_name = data.get("font_name", "")  # 默认空字符串
#    if font_name:   # 只有 font_name 非空才复制
#        filename = font_name + ".ttf"
#        source_path = os.path.join(script_dir,"font", filename)
#
#        target_dir = os.path.join(os.path.expanduser("~"), "Documents","Games",content_name,"game")
#        if not os.path.exists(target_dir):
#            os.makedirs(target_dir)
#        target_path = os.path.join(target_dir, "font.ttf")
#
##        import shutil    # 复制并重命名
#        if content_name !="0":
#            print("文件路11111111111111111111径:" )
#           
#            if os.path.exists(source_path):
#                print("文件路11111111111111111111径:" )
#                shutil.copyfile(source_path, target_path)
#                print("文件路11111111111111111111径:" )
#        
    
    
    
    
    

    external_game_path = os.path.join(docs_dir, "games", content_name,"game")
    
    
    zip_path = os.path.join(docs_dir, "games", content_name, "game.zip")
    extract_dir = os.path.join(docs_dir, "games", content_name)

    if os.path.exists(zip_path):
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_dir)
        # 删除 game.zip
        os.remove(zip_path)

        # 新增 Patch 路径
  
  
           
    if not gamedir:
        # 主路径
        external_game_path = os.path.join(docs_dir, "games", content_name, "game")

        if content_name == "0":
            # content_name 为 0，使用原来的标准逻辑
            candidates = [external_game_path, name, 'game', 'data', 'launcher/game']
            for i in candidates:
                if i == "renpy":
                    continue
                test_dir = os.path.join(basedir, i) if not os.path.isabs(i) else i
                if os.path.isdir(test_dir):
                    gamedir = os.path.abspath(test_dir)
                    break
            else:
                gamedir = os.path.abspath(basedir)

        else:
            # content_name 非 0，执行 Patch 映射逻辑
            content_name1 = content_name.split('-', 1)[0] if '-' in content_name else content_name
            external_game_path1 = os.path.join(docs_dir, "Patch", content_name1, "game")
            if not os.path.exists(external_game_path1):
                os.makedirs(external_game_path1, exist_ok=True)

            # 仍然优先选择 external_game_path 作为 gamedir
            gamedir = os.path.abspath(external_game_path)
            if not os.path.exists(gamedir):
                os.makedirs(gamedir, exist_ok=True)

            # 将 Patch 内容映射到 gamedir
            import shutil
            for root, dirs, files in os.walk(external_game_path1):
                if not files:
                    continue
                rel_path = os.path.relpath(root, external_game_path1)
                target_root = os.path.join(gamedir, rel_path)
                os.makedirs(target_root, exist_ok=True)
                for file in files:
                    src_file = os.path.join(root, file)
                    dst_file = os.path.join(target_root, file)
                    shutil.move(src_file, dst_file)
                    # 移动完成后删除空 Patch 文件夹
                    
                shutil.rmtree(external_game_path1)
 
    return gamedir
              
              
          
          
          
          
    # 记录并返回最终选定的绝对路径
    res = os.path.abspath(gamedir)
    return res
    
def path_to_common(renpy_base):
    docs_dir = os.path.join(os.path.expanduser("~"), "Documents")
    docs_dir1 =  tempfile.gettempdir()
    
    config_file = os.path.join(docs_dir1, "saved_path.txt")
#    config_file = os.path.join(docs_dir, "saved_path.txt")
    if not os.path.exists(config_file):
        with open(config_file, "w") as f:
            pass
    
    gamedir = None
    # 初始化读取内容变量，默认为 "0"
    
    
    content_name = open(config_file).read().strip() if os.path.exists(config_file) and os.path.getsize(config_file) > 0 else "0"

#    if os.path.exists(config_file):
#        # 使用 "w" 模式打开文件，这会自动抹除文件原有的所有内容
#        with open(config_file, 'w') as f:
#            pass # 什么都不写，直接关闭



    external_game_path = os.path.join(docs_dir, "games", content_name,"/renpy/common")
 
 
    
#    if content_name=="cache":
    path = renpy_base + "/renpy/common"
#    else:
#        path = external_game_path
    res = path if os.path.isdir(path) else None
    return res

def path_to_saves(gamedir, save_directory=None):
    import renpy
    
    # 针对 iOS 平台的原生路径捕获
    if renpy.ios:
        from pyobjus import autoclass
        from pyobjus.objc_py_types import enum
        NSSearchPathDirectory = enum("NSSearchPathDirectory", NSDocumentDirectory=9)
        NSSearchPathDomainMask = enum("NSSearchPathDomainMask", NSUserDomainMask=1)
        NSFileManager = autoclass('NSFileManager')
        manager = NSFileManager.defaultManager()
        url = manager.URLsForDirectory_inDomains_(
            NSSearchPathDirectory.NSDocumentDirectory,
            NSSearchPathDomainMask.NSUserDomainMask,
            ).lastObject()
        try:
            rv = url.path().UTF8String()
        except:
            rv = url.path.UTF8String()
        if isinstance(rv, bytes):
            rv = rv.decode("utf-8")
        docs_dir = os.path.join(os.path.expanduser("~"), "Documents")
        docs_dir1 =  tempfile.gettempdir()
        
        config_file = os.path.join(docs_dir1, "saved_path0.txt")
    
        gamedir = None
    # 初始化读取内容变量，默认为 "0"
    
    
        content_name = open(config_file).read().strip() if os.path.exists(config_file) and os.path.getsize(config_file) > 0 else "cache"
        if os.path.exists(config_file):
            # 使用 "w" 模式打开文件，这会自动抹除文件原有的所有内容
            with open(config_file, 'w') as f:
                pass # 什么都不写，直接关闭


    if 1==1:
        # 保留读取 content_name 的逻辑，但不再删除或清空 config_file
        content_name = content_name.split('-', 1)[0] if '-' in content_name else content_name
        rv = os.path.join(rv, "Saves", content_name)
        os.makedirs(rv, exist_ok=True)



    res = os.path.abspath(rv)
    return res

def path_to_renpy_base():
    
    renpy_base = os.path.dirname(os.path.abspath(__file__))
    res = os.path.abspath(renpy_base)
    return res

def path_to_logdir(basedir):
    import renpy
    res = os.environ.get('ANDROID_PUBLIC', basedir) if renpy.android else basedir
    return os.path.abspath(res)
def predefined_searchpath(commondir):
    import renpy
    import os  # 确保导入了 os 模块

    # 1. 基础搜索路径（原有的 game 文件夹）
    searchpath = [ renpy.config.gamedir ]
 
    patch_dir = os.path.join(renpy.config.basedir, "patch")
  
    full_path1=os.path.join(renpy.config.gamedir, "start01.rpy")
    if not os.path.exists(full_path1):
     
    # if os.path.isdir(patch_path):
        # 使用 insert(0, ...) 确保它拥有最高优先级
        searchpath.insert(0, patch_dir)
        # 调试用：在控制台打印确认
        print("Patch directory found and mounted: " + patch_dir)
    # --- Patch 逻辑结束 ---

    if renpy.android:
        # ... (此处保持你原有的 Android 资产包匹配逻辑不变) ...
        # 注意：如果 Android 下也有补丁需求，逻辑相同
        pass
    else:
        # 添加环境变量中的路径
        if "RENPY_SEARCHPATH" in os.environ:
            searchpath.extend(os.environ["RENPY_SEARCHPATH"].split("::"))

    if commondir and os.path.isdir(commondir):
        searchpath.append(commondir)

    if renpy.android or renpy.ios:
        print("Mobile search paths:", " ".join(searchpath))

    return searchpath

# --- 启动逻辑 ---

android = ("ANDROID_PRIVATE" in os.environ)

def main():
    # 启动时重置日志


    renpy_base = path_to_renpy_base()
    sys.path.append(renpy_base)
    warnings.simplefilter("ignore", DeprecationWarning)

    try:
        import renpy.bootstrap
    except ImportError:
        raise

    renpy.__main__ = sys.modules[__name__]
    renpy.bootstrap.bootstrap(renpy_base)

if __name__ == "__main__":
    main()
