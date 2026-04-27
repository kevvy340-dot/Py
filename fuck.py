from telethon import events
import asyncio

@client.on(events.NewMessage(pattern=r"\.fuck"))
async def fuck(event):
    frames = [
        "/",
        "/¯ )",
        "/¯ )\n /¯  /",
        "/¯ )\n /¯  /\n /    /",
        "/¯ )\n /¯  /\n /    /\n /´¯/'   '/´¯¯•¸",
        "/¯ )\n /¯  /\n /    /\n /´¯/'   '/´¯¯•¸\n /'/   /    /       /¨¯\\",
        "/¯ )\n /¯  /\n /    /\n /´¯/'   '/´¯¯•¸\n /'/   /    /       /¨¯\\\n ('(   (   (   (  ¯~/'  ')",
        "/¯ )\n /¯  /\n /    /\n /´¯/'   '/´¯¯•¸\n /'/   /    /       /¨¯\\\n ('(   (   (   (  ¯~/'  ')\n  \\                        /",
        "/¯ )\n /¯  /\n /    /\n /´¯/'   '/´¯¯•¸\n /'/   /    /       /¨¯\\\n ('(   (   (   (  ¯~/'  ')\n  \\                        /\n   \\                _.•´",
        "/¯ )\n /¯  /\n /    /\n /´¯/'   '/´¯¯•¸\n /'/   /    /       /¨¯\\\n ('(   (   (   (  ¯~/'  ')\n  \\                        /\n   \\                _.•´\n    \\              (",
        "/¯ )\n /¯  /\n /    /\n /´¯/'   '/´¯¯•¸\n /'/   /    /       /¨¯\\\n ('(   (   (   (  ¯~/'  ')\n  \\                        /\n   \\                _.•´\n    \\              (\n     \\"
    ]

    msg = await event.reply("...")

    for frame in frames:
        await asyncio.sleep(0.4)
        await msg.edit(frame)
