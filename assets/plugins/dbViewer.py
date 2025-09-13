#
# <! db viewer by ell !>
#

@a.command("dbv")
async def hw(event):
    args = event.raw_text.split(maxsplit=1)
    if len(args) < 2:
        await event.edit("Укажите название БД.")
        return

    await event.edit(f"{args[1]}.sqlite3: {pld.setdb(args[1]).all()}")
