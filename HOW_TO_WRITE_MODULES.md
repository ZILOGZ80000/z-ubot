# =-=-= Как писать модули для Z-ubot =-=-=

Модуль  это отдельный `.py` файл в папке `modules/`. Бот загружает его через `importlib`, регистрирует обработчики команд Telethon и фоновые задачи. Модуль.py нужно положить в `modules/` и загрузить через команду `!load`. При загрузке юзербота все модули загружаются кроме тех что начиноются на _ (их можно загрузить командой)

### =-= Начало =-=
```
from telethon import events # обязательный импорт
async def chek_me(event, client): #чтобы не реагировать на чужие сообщения 
    sender = await event.get_sender()
    me = await client.get_me()
    return not (sender and sender.id == me.id)
```
### =-= Обработка команд =-=
```
@events.register(events.NewMessage(pattern=r"..."))
def kakoe_nibud_ynikalnoe_nazvanie(event):
    if await chek_me(event, client): return
    
    # делаем что нибудь (а вы че думали), например:
    await event.edit(",,,")
```
### =-= Фоновые задачи =-=
```
async def task_1(client): # тут то что нужно делать 
    # делем что нибудь, напимер:
    c = 0
    while True:
        await client.send_message("me",f"Я не придумал что сюда можно написать {c}")
        c += 1
        await asyncio.sleep(3600) 
    
def start_task_1(client): # тут функция запуска таска, можно обернуть в лямбду
    return client.loop.create_task(task_1(client))
BACKGROUND_TASKS = [start_task_1] #список тасков
```

### тут должно быть что то еще но я не знаю что
