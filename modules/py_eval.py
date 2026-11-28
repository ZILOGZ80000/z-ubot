from telethon import events
import subprocess
import sys
import time
async def chek_me(event, client):
    sender = await event.get_sender()
    me = await client.get_me()
    if sender and sender.id == me.id: 
        return False
    else: 
        return True


@events.register(events.NewMessage(pattern=r"^!py (.+)$"))
async def py_eval(event):
    if await chek_me(event, event.client): return 
    expr = event.pattern_match.group(1)
    try:
        result = str(eval(expr))
    except Exception as e:
        result = f"Ой\n{e}"
    await event.edit(result)
    
@events.register(events.NewMessage(pattern=r"^!pyf "))
async def py_file_eval(event):
    if await chek_me(event, event.client): 
        return
    
    code = event.raw_text.replace("!pyf ","")
    sid = int(time.time() * 1000)
    script_path = f"/home/container/userbot/modules/scripts/script_sid{sid}.py"
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(code)
    
    try:
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            timeout=30
        )
        output = result.stdout + (f"\n[stderr]\n{result.stderr}" if result.stderr else "")
    except Exception as e:
        output = f"Ой\n{e}"
    
    await event.edit(f"```\n{output[:4000] or '(пусто)'}\n```\n\nid: {sid}")