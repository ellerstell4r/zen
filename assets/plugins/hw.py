#
# <! hello world by ell !>
#

plda = pld.setdb("hw-ell")
if not plda.get("strings"):
    plda.set("strings", {"hello_message": "hello, world! >w<"})

@a.command("hw")
async def hw(event):
    await event.edit(f"{plda.get('strings').get('hello_message')}")
    #print(f"{plda.get('strings').get('hello_message')}") # дебаг

@a.command("sethw")
async def sethw(event):
    args = event.raw_text.split(maxsplit=1)
    if len(args) < 2:
        await event.edit("Укажи текст, который будет выводиться...")
        return

    data = plda.get("strings", {})
    data["hello_message"] = args[1]
    plda.set("strings", data)
    await event.edit(f"Параметр обновлен на {args[1]}.")
