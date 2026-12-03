<<<<<<< HEAD
# from filterss.check_sub_channel import IsCheckSubChannels
# from loader import bot,db,dp,CHANNELS
# from aiogram.utils.keyboard import InlineKeyboardBuilder
# from aiogram.types import Message,InlineKeyboardButton



# @dp.message(IsCheckSubChannels())
# async def kanalga_obuna(message:Message):
#     text = ""
#     inline_channel = InlineKeyboardBuilder()
#     for index,channel in enumerate(CHANNELS):
#         ChatInviteLink = await bot.create_chat_invite_link(channel)
#         inline_channel.add(InlineKeyboardButton(text=f"{index+1}-kanal",url=ChatInviteLink.invite_link))
#     inline_channel.adjust(1,repeat=True)
#     button = inline_channel.as_markup()
=======
# from filterss.check_sub_channel import IsCheckSubChannels
# from loader import bot,db,dp,CHANNELS
# from aiogram.utils.keyboard import InlineKeyboardBuilder
# from aiogram.types import Message,InlineKeyboardButton



# @dp.message(IsCheckSubChannels())
# async def kanalga_obuna(message:Message):
#     text = ""
#     inline_channel = InlineKeyboardBuilder()
#     for index,channel in enumerate(CHANNELS):
#         ChatInviteLink = await bot.create_chat_invite_link(channel)
#         inline_channel.add(InlineKeyboardButton(text=f"{index+1}-kanal",url=ChatInviteLink.invite_link))
#     inline_channel.adjust(1,repeat=True)
#     button = inline_channel.as_markup()
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
#     await message.answer(f"{text} kanallarga azo bo'ling",reply_markup=button)