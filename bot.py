import discord
from discord.ext import commands
from discord.ui import Button, View

# Инициализация бота
intents = discord.Intents.default()
intents.members = True  # для доступа к списку участников
bot = commands.Bot(command_prefix="!", intents=intents)

# Списки пользователей
main_list = []
reserve_list = []

# Роли
ROLE_TIER1 = "Тир 1"
ROLE_TIER2 = "Тир 2"
ROLE_TIER3 = "Тир 3"

# Функция для создания кнопок
async def create_buttons(ctx):
    button_join = Button(label="Присоединиться", style=discord.ButtonStyle.primary)
    button_leave = Button(label="Покинуть", style=discord.ButtonStyle.danger)
    button_mark = Button(label="Отметиться", style=discord.ButtonStyle.success)

    # Прикрепляем кнопки к виду
    view = View()
    view.add_item(button_join)
    view.add_item(button_leave)
    view.add_item(button_mark)

    await ctx.send("Выберите действие:", view=view)

# Команда для начала
@bot.command()
async def start(ctx):
    await create_buttons(ctx)

# Обработчик для кнопки "Присоединиться"
@bot.event
async def on_button_click(interaction):
    if interaction.custom_id == "Присоединиться":
        if interaction.user not in main_list:
            main_list.append(interaction.user)
            await interaction.response.send_message(f"{interaction.user.name} присоединился!")
        else:
            await interaction.response.send_message(f"{interaction.user.name} уже в списке!")

# Обработчик для кнопки "Покинуть"
@bot.event
async def on_button_click(interaction):
    if interaction.custom_id == "Покинуть":
        if interaction.user in main_list:
            main_list.remove(interaction.user)
            await interaction.response.send_message(f"{interaction.user.name} покинул список.")
        else:
            await interaction.response.send_message(f"{interaction.user.name} не в списке.")

# Обработчик для кнопки "Отметиться"
@bot.event
async def on_button_click(interaction):
    if interaction.custom_id == "Отметиться":
        if interaction.user not in reserve_list:
            reserve_list.append(interaction.user)
            await interaction.response.send_message(f"{interaction.user.name} отметился и перемещен в резерв.")
        else:
            await interaction.response.send_message(f"{interaction.user.name} уже в резерве.")

# Запуск бота
bot.run("MTQ4NTk5MDM5MzY4MTE1MDAxMw.GevJRG.GqWuX09KKUhHESn6ho1tRaNerdxeiQ3fiDQnPM")