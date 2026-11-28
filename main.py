import random
from telethon.sync import TelegramClient, events, functions
from telethon.tl.types import ChannelParticipantsRecent
import time
from deep_translator import GoogleTranslator
from config import ah,ai,rru,ren,colors
from threading import Thread
#from flask import Flask, jsonify, request
import json
import re
import asyncio
from datetime import datetime, timezone
import os, sys, importlib.util

os.makedirs("modules", exist_ok=True)
LOADED_MODULES = {}


async def load_module(name, client):
    if name in LOADED_MODULES:
        return f"Модуль {name} уже загружен"
    path = os.path.join("modules", f"{name}.py")
    if not os.path.exists(path):
        return f"Файл {path} не найден"
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    except Exception as e:
        return f"Ошибка загрузки {name}: {e}"

    handlers, tasks = [], []
    for attr in dir(module):
        obj = getattr(module, attr)
        if events.is_handler(obj):
            client.add_event_handler(obj)
            handlers.append(obj)

    if hasattr(module, "BACKGROUND_TASKS"):
        for task_func in module.BACKGROUND_TASKS:
            task = task_func(client)
            if task:
                tasks.append(task)

    LOADED_MODULES[name] = {"module": module, "handlers": handlers, "tasks": tasks}
    return f"Модуль {name} загружен (handlers: {len(handlers)}, tasks: {len(tasks)})"


async def unload_module(name, client):
    if name not in LOADED_MODULES:
        return f"Модуль {name} не загружен"
    info = LOADED_MODULES.pop(name)
    for h in info["handlers"]:
        try:
            client.remove_event_handler(h)
        except Exception as e:
            print(f"remove_handler: {e}")
    for t in info["tasks"]:
        t.cancel()
    sys.modules.pop(name, None)
    return f"Модуль {name} выгружен"


async def reload_module(name, client):
    await unload_module(name, client)
    return await load_module(name, client)


last_msg_id = 0

def paste_cherez_1(text,char):
    text2 = ""
    for i in text:
        text2 += i + char
    return text2
async def chek_me(event, client):
    sender = await event.get_sender()
    me = await client.get_me()
    if sender and sender.id == me.id: 
        return False
    else: 
        return True
        
with TelegramClient('name',ai, ah, device_model="Desktop",system_version="Windows 10",app_version="4.16.8 x64",lang_code="ru",system_lang_code="ru-RU") as client:
    client.get_dialogs()
    ##### ЛЕСЕНКА #####
    @client.on(events.NewMessage(pattern=r"^(?:UBF1°|!f1) "))
    async def f1(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF1°|!f1)\s+", "", event.raw_text)
        w2 = ""
        w3 = ""
        for i in w:
            w2 += i    
            w3 += w2 + "\n"
        await event.edit(w3)
    ##### СТОЛБИК ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF2°|!f2) "))
    async def f2(event):
        if await chek_me(event, client): return
        w = re.sub(r"^(?:UBF2°|!f2)\s+", "", event.raw_text)
        w = paste_cherez_1(w,"\n")
        await event.edit(w)
    ##### ПРОБЕЛ ####
    @client.on(events.NewMessage(pattern=r"^(?:UB31°|!f3) "))
    async def f3(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF13°|!f3)\s+", "", event.raw_text)
        
        w = paste_cherez_1(w," ")
        await event.edit(w)
    ##### ТИРЕ ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF4°|!f4) "))
    async def f4(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF4°|!f4)\s+", "", event.raw_text)
        w = paste_cherez_1(w,"-")
        await event.edit(w)
    ##### НАОБОРОТ И РЕВЕРС ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF5°|!f5) "))
    async def f5(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF5°|!f5)\s+", "", event.raw_text)
        
        w = w[::-1]
        await event.edit(w)
    ##### КАЛЬКУЛЯТОР ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF6°|!f6) "))
    async def f6(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF6°|!f16)\s+", "", event.raw_text)
        w = re.sub(r'[^0-9+\-*/().\s]', '', w)
        try:
            w = str(eval(w, {"__builtins__": None}, {}))
        except Exception as e:
            w = "Ой" + "\n" + str(e)
            #ыыыыы мне лень парс делать 
        print(w)
        await event.edit(w)
    ##### ПЕРЕВОДЧИК EN -> RU ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF7°|!f7) "))
    async def f7(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF7°|!f7)\s+", "", event.raw_text)
        w = GoogleTranslator(source='auto', target='ru').translate(w)  
        await event.edit(w)
    ##### ПЕРЕВОДЧИК RU -> EN ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF8°|!f8) "))
    async def f8(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF8°|!f8)\s+", "", event.raw_text)
        w = GoogleTranslator(source='auto', target='en').translate(w)  
        await event.edit(w)
    ##### КВАДРАТ ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF9°|!f9) "))
    async def f9(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF9°|!f9)\s+", "", event.raw_text)
        
        w = w*4 +"\n" *4
        await event.edit(w)
    ##### ТОЧКА ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF10°|!f10) "))
    async def f10(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF10°|!f10)\s+", "", event.raw_text)
        
        w = paste_cherez_1(w,".")
        await event.edit(w)
    ##### ТРОЙНЯШКИ И ДВОЙНЯШКИ ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF11°|!f11) "))
    async def f11(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF11°|!f11)\s+", "", event.raw_text)
        
        w2 = ""
        for i in w[:-1]:
            w2 += i * int(w[-1:])
        await event.edit(w2)
    ##### ЦВЕТА ####
    @client.on(events.NewMessage(pattern=r"^(?:UBF12°|!f12) "))
    async def f12(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF12°|!f12)\s+", "", event.raw_text)
        
        try:
            c = colors[w.lower()[0]]
            w = "".join(random.choice(c) for _ in range(3))
        except:
            w = "Ой"
        await event.edit(w)
    
    ########## РАСКЛАДКА ##########
    @client.on(events.NewMessage(pattern=r"^(?:UBF13°|!f13) "))
    async def f13(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF13°|!f13)\s+", "", event.raw_text)
        
        w2 = ""
        for i in w:
            try:
                w += rru[ren.index(i)]
            except:
                w += i
        await event.edit(w2)
    ########## ггггг ##########
    @client.on(events.NewMessage(pattern=r"^(?:UBF14°|!f14) "))
    async def f14(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF13°|!f13)\s+", "", event.raw_text)
        w = w.split(" ")
        amogus =  ["_____ඩා",
                   "____ඩා_",
                   "___ඩා__",
                   "__ඩා___",
                   "_ඩා____",
                   "ඩා_____",
                   "______",]
        print(w)
        if len(w)==3:
            for i,ii in enumerate(amogus):
                amogus[i] = amogus[i].replace("ඩා",w[2])
        for i in amogus*int(w[0]):
            await event.edit("`" + i + "`")
            await asyncio.sleep(float(w[1]))
            
    @client.on(events.NewMessage(pattern=r"^(?:UBF15°|!f15) "))
    async def f15(event):
        if await chek_me(event, client): return 
        w = re.sub(r"^(?:UBF15°|!f15)\s+", "", event.raw_text)
        w.rsplit("\n",maxsplit=1)
        w2 = ""
        for i in w[0]:
            w2 += i
            if not i in (" ","\n"):
                await event.edit(w2)
            await asyncio.sleep(float(w[1]))
    
    @client.on(events.NewMessage(pattern=r"^\."))
    async def f15(event):
        if await chek_me(event, client): return 
        w =event.raw_text
    
        w2 = ""
        for i in w[1:]:
            w2 += i
            if not i in (" ","\n"):
                await event.edit(w2)
            await asyncio.sleep(0.3)

    ##### КОМАНДЫ #####
    @client.on(events.NewMessage(pattern=r"^UBH°"))
    async def cmds(event):
        if await chek_me(event, client): return 
        
        await event.edit("""=-=-= команды юзербота =-=-=
`
Лесенка:  | UBF1° [текст]
Столбик:  | UBF2° [текст]
Пробел:   | UBF3° [текст]
Тире:     | UBF4° [текст]
Реверс:   | UBF5° [текст]
Кальк:    | UBF6° [пример]
RU -> EN: | UBF7° [текст]
EN -> RU: | UBF8° [текст]
Квадрат:  | UBF9° [текст]
Точка:    | UBF10° [текст]
ИИггрраа: | UBF11° [текст][цифра]
Цвета:    | UBF12° [первая буква цвета]
Раскладка:| UBF13° [англ текст]
Анимация: | UBF14° [кадры] [задержка] [ඩා]
Печаталка:| UBF15° [текст] /n [задержка]
Команды:  | UBH°
`
Стикеры: [тык](https://t.me/addstickers/KotiVoiteliKVshniciIgry), [тык2](https://t.me/addstickers/aeshliemini_by_fStikBot)
""")
    @client.on(events.NewMessage(pattern=r"^!help"))
    async def help(event):
        if await chek_me(event, client): return 
        t = time.monotonic()
        await client(functions.PingRequest(ping_id=0))
        ms = round((time.monotonic() - t) * 1000)
        await event.edit(f"""=-=-= команды юзербота =-=-=
=-= авто мини игры =-=
`Лесенка:  | !f1 [текст]
Столбик:  | !f2 [текст]
Пробел:   | !f3 [текст]
Тире:     | !f4 [текст]
Реверс:   | !f5 [текст]
Кальк:    | !f6 [пример]
RU -> EN: | !f7 [текст]
EN -> RU: | !f8 [текст]
Квадрат:  | !f9 [текст]
Точка:    | !f10 [текст]
ИИггрраа: | !f11 [текст][цифра]
Цвета:    | !f12 [первая буква цвета]
Раскладка:| !f13 [англ текст]
Анимация: | !f14 [кадры] [задержка] [ඩා]
Печаталка:| !f15 [текст] /n [задержка]`
Печать2:  | .[текст]
=-= модули =-=
`Запуск:   | !load [модуль]
Стоп:     | !unload [модуль]
Рестарт:  | !reload [модуль]
Модули:   | !modules`

`Команды:  | !help`

Пинг: {ms} мс"
Стикеры: [тык](https://t.me/addstickers/KotiVoiteliKVshniciIgry), [тык2](https://t.me/addstickers/aeshliemini_by_fStikBot)""")
    print("Started")
    
    @client.on(events.NewMessage(pattern=r"^!load (\w+)$"))
    async def cmd_load(event):
        if await chek_me(event, client): return
        await event.edit(await load_module(event.pattern_match.group(1), client))

    @client.on(events.NewMessage(pattern=r"^!unload (\w+)$"))
    async def cmd_unload(event):
        if await chek_me(event, client): return
        await event.edit(await unload_module(event.pattern_match.group(1), client))

    @client.on(events.NewMessage(pattern=r"^!reload (\w+)$"))
    async def cmd_reload(event):
        if await chek_me(event, client): return
        await event.edit(await reload_module(event.pattern_match.group(1), client))

    @client.on(events.NewMessage(pattern=r"^!modules$"))
    async def cmd_modules(event):
        if await chek_me(event, client): return
        if not LOADED_MODULES:
            await event.edit("Нет загруженных модулей")
            return
        text = "Модули:\n" + "\n".join(
            f"• {n} (h:{len(i['handlers'])}, t:{len(i['tasks'])})"
            for n, i in LOADED_MODULES.items()
        )
        await event.edit(text)
    async def autoload():
        for fname in os.listdir("modules"):
            if fname.endswith(".py") and not fname.startswith("_"):
                name = fname[:-3]
                print(await load_module(name, client))

    client.loop.create_task(autoload())
    client.run_until_disconnected()