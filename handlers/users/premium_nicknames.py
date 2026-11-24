import random

PREMIUM_NICKNAMES = {
    "gaming": [
        "ㅤㅤ𒆜ᴘʀᴏ ɢᴀᴍᴇʀ𒆜ㅤㅤ", "ㅤㅤ乂ᴋɪʟʟᴇʀ ɢᴀᴍᴇʀ乂ㅤㅤ", "ㅤㅤ☠ᴅᴀʀᴋ ᴘʟᴀʏᴇʀ☠ㅤㅤ",
        "ㅤㅤ🎮ᴇʟᴇᴄᴛʀᴏ ɢᴀᴍᴇʀ🎮ㅤㅤ", "ㅤㅤ⚡ǫᴜɪᴄᴋ sᴄᴏᴘᴇ⚡ㅤㅤ", "ㅤㅤ🎯ʜᴇᴀᴅ sʜᴏᴛ🎯ㅤㅤ",
        "ㅤㅤ🔥ᴜʟᴛʀᴀ ᴘʟᴀʏ🔥ㅤㅤ", "ㅤㅤ💀ɴɪɢʜᴛ ᴍᴏᴅᴇ💀ㅤㅤ", "ㅤㅤ👾ʀᴇᴛʀᴏ ɢᴀᴍᴇʀ👾ㅤㅤ",
        "ㅤㅤ🕹ᴘɪxᴇʟ ᴡᴀʀʀɪᴏʀ🕹ㅤㅤ"
    ],
    "love": [
        "ㅤㅤ💕sᴇᴠɢɪʟɪᴍ💕ㅤㅤ", "ㅤㅤ💖ʏᴜʀᴀᴋ ᴇɢᴀꜱɪ💖ㅤㅤ", "ㅤㅤ💗ᴍᴜʜᴀʙʙᴀᴛ💗ㅤㅤ",
        "ㅤㅤ💝ǫᴀʟʙ ᴍᴀʟɪᴋᴀꜱɪ💝ㅤㅤ", "ㅤㅤ💘ʟᴏᴠᴇʟʏ ᴘʀɪɴᴄᴇꜱꜱ💘ㅤㅤ", "ㅤㅤ💓sᴇᴠɢɪ ᴅᴇɴɢɪᴢɪ💓ㅤㅤ",
        "ㅤㅤ💜ʀᴏᴍᴀɴᴛɪᴋ💜ㅤㅤ", "ㅤㅤ💟ʜᴇᴀʀᴛ ᴏꜰ ɢᴏʟᴅ💟ㅤㅤ", "ㅤㅤ🌹ʀᴏꜱᴇ ʟᴏᴠᴇ🌹ㅤㅤ",
        "ㅤㅤ💋ᴋɪꜱꜱ ᴍᴇ💋ㅤㅤ"
    ],
    "anime": [
        "ㅤㅤ🌸ᴀɴɪᴍᴇ ʟᴏᴠᴇʀ🌸ㅤㅤ", "ㅤㅤ🗡ɴᴀʀᴜᴛᴏ ꜰᴀɴ🗡ㅤㅤ", "ㅤㅤ⚔sᴀꜱᴜᴋᴇ ᴋᴜɴ⚔ㅤㅤ",
        "ㅤㅤ👹ᴅᴇᴍᴏɴ ꜱʟᴀʏᴇʀ👹ㅤㅤ", "ㅤㅤ🌸sᴀᴋᴜʀᴀ ʜᴀʀᴜɴᴏ🌸ㅤㅤ", "ㅤㅤ🔥ᴛᴀɴᴊɪʀᴏᴜ🔥ㅤㅤ",
        "ㅤㅤ👘ᴋɪᴍᴇᴛꜱᴜ ɴᴏ ʏᴀɪʙᴀ👘ㅤㅤ", "ㅤㅤ🌟ᴍɪᴅᴏʀɪʏᴀ🌟ㅤㅤ", "ㅤㅤ💥ʟᴇᴠɪ ᴀᴄᴋᴇʀᴍᴀɴ💥ㅤㅤ",
        "ㅤㅤ🐉ᴅʀᴀɢᴏɴ ʙᴀʟʟ🐉ㅤㅤ"
    ],
    "tiktok": [
        "ㅤㅤ🎵ᴛɪᴋᴛᴏᴋ ꜱᴛᴀʀ🎵ㅤㅤ", "ㅤㅤ📱ᴠɪʀᴀʟ ᴋɪᴅ📱ㅤㅤ", "ㅤㅤ🔥ᴛʀᴇɴᴅɪɴɢ🔥ㅤㅤ",
        "ㅤㅤ🎶ᴅᴀɴᴄᴇ Qᴜᴇᴇɴ🎶ㅤㅤ", "ㅤㅤ📸ɪɴꜰʟᴜᴇɴᴄᴇʀ📸ㅤㅤ", "ㅤㅤ⭐ꜱᴏᴄɪᴀʟ ᴍᴇᴅɪᴀ⭐ㅤㅤ",
        "ㅤㅤ🎬ᴄᴏɴᴛᴇɴᴛ ᴄʀᴇᴀᴛᴏʀ🎬ㅤㅤ", "ㅤㅤ💫ᴠɪʀᴀʟ ᴠɪʙᴇꜱ💫ㅤㅤ", "ㅤㅤ🎧ᴍᴜꜱɪᴄ ʟᴏᴠᴇʀ🎧ㅤㅤ",
        "ㅤㅤ📹ᴛɪᴋᴛᴏᴋ ᴍᴀꜱᴛᴇʀ📹ㅤㅤ"
    ],
    "savage": [
        "ㅤㅤ😈ꜱᴀᴠᴀɢᴇ ᴋɪɴɢ😈ㅤㅤ", "ㅤㅤ🔥ᴅᴀʀᴋ ꜱᴏᴜʟ🔥ㅤㅤ", "ㅤㅤ💀ᴅᴇᴠɪʟ💀ㅤㅤ",
        "ㅤㅤ👿ʀᴜᴅᴇ ʙᴏʏ👿ㅤㅤ", "ㅤㅤ😤ɴᴏ ᴛᴀʟᴋ😤ㅤㅤ", "ㅤㅤ💢ʀᴀɢᴇ💢ㅤㅤ",
        "ㅤㅤ🗿ꜱᴛᴏɴᴇ ᴄᴏʟᴅ🗿ㅤㅤ", "ㅤㅤ🖤ʙᴀᴅ ʙᴏʏ🖤ㅤㅤ", "ㅤㅤ👺ᴍɪꜱᴄʜɪᴇꜰ👺ㅤㅤ",
        "ㅤㅤ🔥ᴡɪʟᴅ ꜰɪʀᴇ🔥ㅤㅤ"
    ],
    "aesthetic": [
        "ㅤㅤ🌿ᴀᴇꜱᴛʜᴇᴛɪᴄ🌿ㅤㅤ", "ㅤㅤ🌸ᴘᴀꜱᴛᴇʟ ᴅʀᴇᴀᴍ🌸ㅤㅤ", "ㅤㅤ🌙ᴍᴏᴏɴʟɪɢʜᴛ🌙ㅤㅤ",
        "ㅤㅤ✨ɢʟɪᴛᴛᴇʀ✨ㅤㅤ", "ㅤㅤ🌊ᴏᴄᴇᴀɴ ᴠɪʙᴇꜱ🌊ㅤㅤ", "ㅤㅤ🦋ʙᴜᴛᴛᴇʀꜰʟʏ🦋ㅤㅤ",
        "ㅤㅤ🌺ᴛʀᴏᴘɪᴄᴀʟ🌺ㅤㅤ", "ㅤㅤ🌅ꜱᴜɴꜱᴇᴛ🌅ㅤㅤ", "ㅤㅤ💫ꜱᴛᴀʀʟɪɢʜᴛ💫ㅤㅤ",
        "ㅤㅤ🌸ᴄʜᴇʀʀʏ ʙʟᴏꜱꜱᴏᴍ🌸ㅤㅤ"
    ],
    "sport": [
        "ㅤㅤ⚽ꜰᴏᴏᴛʙᴀʟʟᴇʀ⚽ㅤㅤ", "ㅤㅤ🏀ʙᴀꜱᴋᴇᴛ ʀᴇx🏀ㅤㅤ", "ㅤㅤ🥊ꜰɪɢʜᴛᴇʀ🥊ㅤㅤ",
        "ㅤㅤ🏃ʀᴜɴɴᴇʀ🏃ㅤㅤ", "ㅤㅤ💪ꜱᴛʀᴏɴɢ ᴍᴀɴ💪ㅤㅤ", "ㅤㅤ⚡ᴀᴛʜʟᴇᴛᴇ⚡ㅤㅤ",
        "ㅤㅤ🏋️ɢʏᴍ ʀᴀᴛ🏋️ㅤㅤ", "ㅤㅤ🥇ᴄʜᴀᴍᴘɪᴏɴ🥇ㅤㅤ", "ㅤㅤ🎯ꜱʜᴀʀᴘꜱʜᴏᴏᴛᴇʀ🎯ㅤㅤ",
        "ㅤㅤ🏆ᴡɪɴɴᴇʀ🏆ㅤㅤ"
    ],
    "music": [
        "ㅤㅤ🎵ᴍᴇʟᴏᴍᴀɴ🎵ㅤㅤ", "ㅤㅤ🎸ʀᴏᴄᴋꜱᴛᴀʀ🎸ㅤㅤ", "ㅤㅤ🎤ꜱɪɴɢᴇʀ🎤ㅤㅤ",
        "ㅤㅤ🎧ᴍᴜꜱɪᴄ ʟᴏᴠᴇʀ🎧ㅤㅤ", "ㅤㅤ🎹ᴘɪᴀɴᴏ ᴍᴀɴ🎹ㅤㅤ", "ㅤㅤ🥁ᴅʀᴜᴍᴍᴇʀ🥁ㅤㅤ",
        "ㅤㅤ🎻ᴠɪᴏʟɪɴɪꜱᴛ🎻ㅤㅤ", "ㅤㅤ🎤ʀᴀᴘᴘᴇʀ🎤ㅤㅤ", "ㅤㅤ🎵ʙᴇᴀᴛ ᴍᴀᴋᴇʀ🎵ㅤㅤ",
        "ㅤㅤ🎶ʜᴀʀᴍᴏɴʏ🎶ㅤㅤ"
    ],
    "luxury": [
        "ㅤㅤ👑ᴋɪɴɢ👑ㅤㅤ", "ㅤㅤ💎ᴅɪᴀᴍᴏɴᴅ💎ㅤㅤ", "ㅤㅤ💰ʀɪᴄʜ ᴍᴀɴ💰ㅤㅤ",
        "ㅤㅤ🤑ᴍᴏɴᴇʏ ᴍᴀᴋᴇʀ🤑ㅤㅤ", "ㅤㅤ💵ᴄᴀꜱʜ ꜰʟᴏᴡ💵ㅤㅤ", "ㅤㅤ🏦ʙᴏꜱꜱ🏦ㅤㅤ",
        "ㅤㅤ⌚ʀᴏʟᴇx⌚ㅤㅤ", "ㅤㅤ🚗ʟᴀᴍʙᴏ🚗ㅤㅤ", "ㅤㅤ🥂ᴠɪᴘ🥂ㅤㅤ",
        "ㅤㅤ💳ɢᴏʟᴅ ᴄᴀʀᴅ💳ㅤㅤ"
    ],
    "emoji": [
        "ㅤㅤ😎ᴄᴏᴏʟ ɢᴜʏ😎ㅤㅤ", "ㅤㅤ🤩ꜱᴛᴀʀ ʙᴏʏ🤩ㅤㅤ", "ㅤㅤ🥺ᴄᴜᴛɪᴇ🥺ㅤㅤ",
        "ㅤㅤ😈ʙᴀᴅ ʙᴏʏ😈ㅤㅤ", "ㅤㅤ👻ꜱᴘᴏᴏᴋʏ👻ㅤㅤ", "ㅤㅤ🤖ʀᴏʙᴏᴛ🤖ㅤㅤ",
        "ㅤㅤ👽ᴇxᴛʀᴀᴛᴇʀʀᴇꜱᴛʀɪᴀʟ👽ㅤㅤ", "ㅤㅤ🦸ʜᴇʀᴏ🦸ㅤㅤ", "ㅤㅤ🧙ᴡɪᴢᴀʀᴅ🧙ㅤㅤ",
        "ㅤㅤ🦄ᴜɴɪᴄᴏʀɴ🦄ㅤㅤ"
    ],
    "nature": [
        "ㅤㅤ🌲ꜰᴏʀᴇꜱᴛ ᴍᴀɴ🌲ㅤㅤ", "ㅤㅤ🌸ꜰʟᴏᴡᴇʀ ᴘᴏᴡᴇʀ🌸ㅤㅤ", "ㅤㅤ🌊ᴏᴄᴇᴀɴ ꜱᴏᴜʟ🌊ㅤㅤ",
        "ㅤㅤ⛰ᴍᴏᴜɴᴛᴀɪɴᴇᴇʀ⛰ㅤㅤ", "ㅤㅤ🌋ᴠᴏʟᴄᴀɴᴏ🌋ㅤㅤ", "ㅤㅤ🌴ʙᴇᴀᴄʜ ʟᴏᴠᴇʀ🌴ㅤㅤ",
        "ㅤㅤ🌙ᴍᴏᴏɴ ᴡᴀʟᴋᴇʀ🌙ㅤㅤ", "ㅤㅤ☀️ꜱᴜɴ ꜱʜɪɴᴇ☀️ㅤㅤ", "ㅤㅤ⭐ꜱᴛᴀʀ ɢᴀᴢᴇʀ⭐ㅤㅤ",
        "ㅤㅤ🌍ᴇᴀʀᴛʜ ʟᴏᴠᴇʀ🌍ㅤㅤ"
    ],
    "fantasy": [
        "ㅤㅤ🐉ᴅʀᴀɢᴏɴ ʟᴏʀᴅ🐉ㅤㅤ", "ㅤㅤ🧝ᴇʟꜰ ᴡᴀʀʀɪᴏʀ🧝ㅤㅤ", "ㅤㅤ🦄ᴜɴɪᴄᴏʀɴ ʀɪᴅᴇʀ🦄ㅤㅤ",
        "ㅤㅤ🧙ᴡɪᴢᴀʀᴅ ᴍᴀꜱᴛᴇʀ🧙ㅤㅤ", "ㅤㅤ🗡ᴋɴɪɢʜᴛ🗡ㅤㅤ", "ㅤㅤ🏰ᴄᴀꜱᴛʟᴇ ᴋᴇᴇᴘᴇʀ🏰ㅤㅤ",
        "ㅤㅤ⚔ᴅᴜᴇʟɪꜱᴛ⚔ㅤㅤ", "ㅤㅤ🛡ᴘᴀʟᴀᴅɪɴ🛡ㅤㅤ", "ㅤㅤ🧚ꜰᴀɪʀʏ🧚ㅤㅤ",
        "ㅤㅤ🌌ᴅʀᴇᴀᴍᴡᴀʟᴋᴇʀ🌌ㅤㅤ"
    ],
    "dark": [
        "ㅤㅤ🌑ᴅᴀʀᴋ ᴡɪɴɢ🌑ㅤㅤ", "ㅤㅤ🦇ʙᴀᴛ ᴍᴀɴ🦇ㅤㅤ", "ㅤㅤ🌚ᴅᴀʀᴋ ᴍᴏᴏɴ🌚ㅤㅤ",
        "ㅤㅤ👁ꜱʜᴀᴅᴏᴡ ᴡᴀᴛᴄʜᴇʀ👁ㅤㅤ", "ㅤㅤ🌑ᴇᴄʟɪᴘꜱᴇ🌑ㅤㅤ", "ㅤㅤ🕯ᴅᴀʀᴋ ᴄᴀɴᴅʟᴇ🕯ㅤㅤ",
        "ㅤㅤ🖤ʙʟᴀᴄᴋ ꜱᴏᴜʟ🖤ㅤㅤ", "ㅤㅤ🌃ɴɪɢʜᴛ ᴄʀᴀᴡʟᴇʀ🌃ㅤㅤ", "ㅤㅤ🌑ᴅᴀʀᴋ ᴅʀᴇᴀᴍ🌑ㅤㅤ",
        "ㅤㅤ🕸ꜱᴘɪᴅᴇʀ🕸ㅤㅤ"
    ],
    "cute": [
        "ㅤㅤ🐱ᴄᴜᴛᴇ ᴄᴀᴛ🐱ㅤㅤ", "ㅤㅤ🐰ʙᴜɴɴʏ🐰ㅤㅤ", "ㅤㅤ🦊ꜰᴏxʏ🦊ㅤㅤ",
        "ㅤㅤ🐼ᴘᴀɴᴅᴀ🐼ㅤㅤ", "ㅤㅤ🐨ᴋᴏᴀʟᴀ🐨ㅤㅤ", "ㅤㅤ🦝ʀᴀᴄᴄᴏᴏɴ🦝ㅤㅤ",
        "ㅤㅤ🐥ᴄʜɪᴄᴋ🐥ㅤㅤ", "ㅤㅤ🦋ʙᴜᴛᴛᴇʀꜰʟʏ🦋ㅤㅤ", "ㅤㅤ🐝ʜᴏɴᴇʏ ʙᴇᴇ🐝ㅤㅤ",
        "ㅤㅤ🌸ᴄᴜᴛɪᴇ🌸ㅤㅤ"
    ],
    "ninja": [
        "ㅤㅤ🥷ɴɪɴᴊᴀ ᴡᴀʀʀɪᴏʀ🥷ㅤㅤ", "ㅤㅤ🗡ꜱʜɪɴᴏʙɪ🗡ㅤㅤ", "ㅤㅤ🌙ɴɪɢʜᴛ ɴɪɴᴊᴀ🌙ㅤㅤ",
        "ㅤㅤ💨ᴡɪɴᴅ ꜱᴛʀɪᴋᴇ💨ㅤㅤ", "ㅤㅤ👤ꜱʜᴀᴅᴏᴡ ᴋɪʟʟᴇʀ👤ㅤㅤ", "ㅤㅤ⚡ǫᴜɪᴄᴋ ꜱᴛʀɪᴋᴇ⚡ㅤㅤ",
        "ㅤㅤ🎯ꜱᴛᴇᴀʟᴛʜ ᴍᴀꜱᴛᴇʀ🎯ㅤㅤ", "ㅤㅤ🗡ʙʟᴀᴅᴇ ᴍᴀꜱᴛᴇʀ🗡ㅤㅤ", "ㅤㅤ🥷ꜱʜᴀᴅᴏᴡ ᴡᴀʀʀɪᴏʀ🥷ㅤㅤ",
        "ㅤㅤ🌀ᴛᴡɪꜱᴛᴇᴅ ꜰᴏʀᴄᴇ🌀ㅤㅤ"
    ],
    "uzbek": [
        "𓆩🇺🇿 ᴏ'ᴢʙᴇᴋ ʀᴜʜɪ 🇺🇿𓆪", "✦ ᴛᴜʀᴏɴ ᴍᴇʀᴏꜱ ✦", "『 ᴛᴏꜱʜᴋᴇɴᴛ ᴠɪʙᴇ 』",
        "☾ ᴏʀɪʏᴀᴛ ᴠᴀ ɢ'ᴜʀᴜʀ ☽", "♛ ᴛᴜʀᴋɪꜱᴛᴏɴ ᴍᴇʀᴏꜱ ♛", "✧ ᴏ'ᴢʙᴇᴋ ʟᴇɢᴇɴᴅ ✧",
        "༺ ᴛᴜʀᴏɴ ꜱʜᴏʜɪ ༻", "⟡ ꜱᴀᴍᴀʀǫᴀɴᴅ ɴɪɢʜᴛ ⟡", "⚡ ᴍᴀʀᴅ ᴏ'ɢ'ʟᴏɴ ⚡",
        "❀ ᴏ'ᴢʙᴇɢɪᴍ ɢᴏ'ᴢᴀʟɪ ❀",
    ],
    "minimal": [
        "— ᴄᴀʟᴍ ᴍɪɴᴅ —", "⟡ ᴛʜᴇ ᴏɴᴇ ⟡", "『 ᴏɴʟʏ ᴍᴇ 』", "✦ ʟᴇss ɪs ᴍᴏʀᴇ ✦",
        "☾ ᴀғᴛᴇʀ ʜᴏᴜʀs ☽", "⌜ ᴍɪᴅɴɪɢʜᴛ ⌟", "♛ ᴄʟᴀss ᴀᴄᴛ ♛", "⋆ ᴘᴜʀᴇ ᴠɪʙᴇ ⋆",
        "𓆩 ᴜɴɪǫᴜᴇ 𓆪", "❦ ǫᴜɪᴇᴛ ʟᴜxᴜʀʏ ❦",
    ],
}

CATEGORIES = list(PREMIUM_NICKNAMES.keys())

PERSONAL_TAGS = {
    "gaming": ["clutch", "respawn", "pixel", "nova", "rift", "ace", "gg", "afterglow"],
    "love": ["muse", "bloom", "moon", "honey", "rose", "soft era", "glow", "amour"],
    "anime": ["kage", "ronin", "hoshi", "sora", "kitsune", "yoru", "senpai", "oni"],
    "tiktok": ["on air", "main feed", "loop", "scene one", "soft launch", "viral era", "replay", "daily edit"],
    "savage": ["no reply", "cold mode", "zero noise", "untamed", "wild card", "raw", "no mercy", "off grid"],
    "aesthetic": ["soft focus", "velvet dusk", "moonwashed", "quiet glow", "blue hour", "slow bloom", "daydream", "haze"],
    "sport": ["match point", "prime form", "full pace", "overtime", "fast lane", "top seed", "game face", "win mode"],
    "music": ["side b", "afterhours", "lowkey.fm", "echo room", "soft noise", "reverb", "track 01", "vinyl soul"],
    "luxury": ["private edit", "maison", "rare form", "atelier", "no. 01", "first class", "signature", "gold hour"],
    "emoji": ["good energy", "tiny chaos", "mood.exe", "happy pixel", "soft chaos", "sunny side", "lowkey fun", "little spark"],
    "nature": ["wildflower", "moss & moon", "riverlight", "fern era", "dawn tide", "cloud garden", "earthside", "sunroom"],
    "fantasy": ["starborn", "moon lore", "fae blood", "spellbound", "mythic", "dream realm", "silver rune", "wild magic"],
    "dark": ["noir hour", "black velvet", "after dusk", "soft haunt", "void bloom", "night archive", "ghost note", "eclipse"],
    "cute": ["peachy", "tiny bloom", "honey cloud", "bunny era", "softie club", "berry moon", "pocket angel", "puff"],
    "ninja": ["silent mode", "shadowline", "night shift", "ghost step", "ronin code", "hidden leaf", "zero trace", "black sash"],
    "uzbek": ["turon meros", "samarqand night", "toshkent soul", "o'zbegim", "oriyat", "navo", "yulduzli tun", "turon"],
    "minimal": ["still here", "no rush", "soft signal", "quietly", "offline", "plain sight", "slow days", "just enough"],
}


def get_personalized_premium_nicknames(name: str, category: str, count: int = 15) -> list[str]:
    """Create curated display names that keep the supplied name at the center."""
    from . import nick_styles

    clean = " ".join(name.split())[:20]
    tags = PERSONAL_TAGS.get(category, PERSONAL_TAGS["minimal"])
    style_map = dict(nick_styles.FONTS)
    styles = ["Bold", "Script", "Fraktur", "Double", "Sans Bold", "Mono"]
    patterns = [
        lambda n, tag: f"{n} · {tag}",
        lambda n, tag: f"{n}.{tag.replace(' ', '')}",
        lambda n, tag: f"𓆩 {n} 𓆪 · {tag}",
        lambda n, tag: f"『{n}』 {tag}",
        lambda n, tag: f"{n} × {tag}",
        lambda n, tag: f"{n} / {tag}",
    ]
    options = []
    for tag in tags:
        options.extend(pattern(clean, tag) for pattern in patterns)
        style = random.choice(styles)
        styled = nick_styles.preserve_initial_capital(clean, nick_styles.apply(clean, style_map[style]))
        options.append(f"✦ {styled} · {tag} ✦")
    random.shuffle(options)
    return list(dict.fromkeys(options))[:count]


def get_all_categories():
    return CATEGORIES


def get_premium_nicknames(category, count=15):
    if category in PREMIUM_NICKNAMES:
        names = PREMIUM_NICKNAMES[category]
        if count >= len(names):
            return names
        return random.sample(names, count)
    return []
