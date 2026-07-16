import discord
import os
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='*', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')

@bot.command()
async def eren(ctx):

    guia = (
        "🔵 **Azul:** Papel (caderno, caixa de papelão, papel de prova, apostila, shopee, folha)\n"
        "🔴 **Vermelho:** Plástico (garrafa pet, doritos, fini, cheetos, ruffles, trakinas, chiclete, copinho, sacola, embalagem, isopor)\n"
        "🟢 **Verde:** Vidro (copo, garrafa de vidro, pote de conserva)\n"
        "🟡 **Amarelo:** Metal (latinha de refri, monster, red bull, tampinha, prego)\n"
        "🟤 **Marrom:** Orgânico (resto de comida, pizza, hamburguer, coxinha, pastel, miojo, biscoito, bolacha, casca de fruta, pão)"
    )
    await ctx.send(guia)

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    texto = message.content.lower().strip()
    
    if any(palavra in texto for palavra in ["comida", "maca", "maçã", "banana", "casca", "resto", "pao", "pão", "alface", "tomate", "fruta", "verdura", "pizza", "hamburguer", "coxinha", "pastel", "miojo", "biscoito", "bolacha"]):
        await message.channel.send(f"♻️ **[{message.content}]** adolescente enviou para a **Lixeira Marrom 🟤 (Orgânico)**!")
    
    elif any(palavra in texto for palavra in ["plastico", "garrafa", "sacola", "copinho", "pote", "embalagem", "pet", "sacolinha", "doritos", "salgadinho", "fini", "cheetos", "ruffles", "trakinas", "chiclete", "isopor"]):
        if "vidro" not in texto:
            await message.channel.send(f"♻️ **[{message.content}]** adolescente enviou para a **Lixeira Vermelha 🔴 (Plástico)**!")

    elif any(palavra in texto for palavra in ["papel", "papelao", "folha", "caderno", "jornal", "caixa", "prova", "apostila", "shopee"]):
        await message.channel.send(f"♻️ **[{message.content}]** adolescente enviou para a **Lixeira Azul 🔵 (Papel)**!")
  
    elif any(palavra in texto for palavra in ["vidro", "copo"]):
        await message.channel.send(f"♻️ **[{message.content}]** adolescente enviou para a **Lixeira Verde 🟢 (Vidro)**!")

    elif any(palavra in texto for palavra in ["metal", "latinha", "tampinha", "prego", "aluminio", "monster", "red bull"]):
        await message.channel.send(f"♻️ **[{message.content}]** adolescente enviou para a **Lixeira Amarela 🟡 (Metal)**!")

    await bot.process_commands(message)

bot.run('.........')
