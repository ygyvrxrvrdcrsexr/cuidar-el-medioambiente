import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def residuos(ctx):
    await ctx.send("para cuidar el medioambiente de los resuiduos puedes evitar plasticos o materiales desechables o utilizalos con menor frecuencia, tambien podrias reutilizarlos y hacer otra cosas utiles con el residuo o utilizarla de nuevo")

@bot.command()
async def aire(ctx):
    await ctx.send("para cuidar el aire del medioambiente puedes caminar o usar bicicleta mas frecuentemente o evitar uso del los vehiculos en tiempos largos y ineficientes, tambien podrias cuidar la elctricidad y evitar el consumo de aparatos sin uso")

@bot.command()
async def agua(ctx):
    await ctx.send("no tienes que dejar las llaves de agua encendidas o usar el agua por mucho tiempo y tambien evitar tirar basura como plasticos o basura al mar, lagos o rios")
