import discord
from funciones import gen_pass
from settings import token
from discord.ext import commands
import random
import os 
import requests 

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def saludo(ctx, nombre:str):
    await ctx.send(f"Hola {nombre} bienvenido a mi bot de discord!" )

@bot.command()
async def suma(ctx, num1:int,num2:int):
    await ctx.send(f"La suma de {num1} + {num2} es {num1 + num2}" )

@bot.command()
async def password(ctx, num:int):
    await ctx.send(f"Tu contraseña es: {gen_pass(num)}")

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)

@bot.group()
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')

@bot.command()
async def limpiar(ctx):
    await ctx.channel.purge()
    await ctx.send("Messages eliminados", delete_after = 3)

@bot.command()
async def ayuda(ctx):
    await ctx.send("Para activar los funciones:")
    await ctx.send("Introducirse al usuario: !hello")
    await ctx.send("Reir: !heh, y el cantidad de veces que quieres que rie.")
    await ctx.send("Saludar a qualquier persona: !saludo, y a quien saluda el mensaje.")
    await ctx.send("Sumar: !suma, requiere agregar dos numeros.")
    await ctx.send("Generar un constraseña: !password, de quantos letras seria el password.")
    await ctx.send("Repitir: !repeat, quantos veces repite.")
    await ctx.send("Cool o no cool: !cool, el usuario.")
    await ctx.send("Borrar los mensajes previos: !limpiar")

@bot.command()
async def meme(ctx):
    with open("imagenes/meme1.jpeg", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def memes(ctx):
    memes = random.choice(os.listdir("imagenes"))
    with open(f"imagenes/{memes}", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def nota(ctx):
    with open("nota.txt", "rb") as f:
        archivo = discord.File(f)
    await ctx.send(file=archivo)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

def get_dog_image_url():    
    url = "https://random.dog/woof.json"
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('dog')
async def dog(ctx):
    '''Una vez que llamamos al comando dog, 
    el programa llama a la función get_dog_image_url'''
    image_url = get_dog_image_url()
    await ctx.send(image_url)

def get_fox_image_url():
    url = "https://randomfox.ca/floof/"
    res = requests.get(url)
    data = res.json()
    return data["image"]


@bot.command('fox')
async def fox(ctx):
    '''Una vez que llamamos al comando fox, 
    el programa llama a la función get_fox_image_url'''
    image_url = get_fox_image_url()
    await ctx.send(image_url)

def get_cat_image_url():
    url = "https://some-random-api.com/animal/cat"
    res = requests.get(url)
    data = res.json()
    return data["image"]


@bot.command('cat')
async def cat(ctx):
    '''Una vez que llamamos al comando cat, 
    el programa llama a la función get_cat_image_url'''
    image_url = get_cat_image_url()
    await ctx.send(image_url)

def get_panda_image_url():
    url = "https://some-random-api.com/animal/panda"
    res = requests.get(url)
    data = res.json()
    return data["image"]


@bot.command('panda')
async def panda(ctx):
    '''Una vez que llamamos al comando panda, 
    el programa llama a la función get_panda_image_url'''
    image_url = get_panda_image_url()
    await ctx.send(image_url)

def get_bird_image_url():
    url = "https://some-random-api.com/animal/bird"
    res = requests.get(url)
    data = res.json()
    return data["image"]


@bot.command('bird')
async def bird(ctx):
    '''Una vez que llamamos al comando bird, 
    el programa llama a la función get_bird_image_url'''
    image_url = get_bird_image_url()
    await ctx.send(image_url)

def get_red_panda_image_url():
    url = "https://some-random-api.com/animal/red_panda"
    res = requests.get(url)
    data = res.json()
    return data["image"]


@bot.command('red_panda')
async def red_panda(ctx):
    '''Una vez que llamamos al comando red_panda, 
    el programa llama a la función get_red_panda_image_url'''
    image_url = get_red_panda_image_url()
    await ctx.send(image_url)

def get_koala_image_url():
    url = "https://some-random-api.com/animal/koala"
    res = requests.get(url)
    data = res.json()
    return data["image"]


@bot.command('koala')
async def koala(ctx):
    '''Una vez que llamamos al comando koala, 
    el programa llama a la función get_koala_image_url'''
    image_url = get_koala_image_url()
    await ctx.send(image_url)

def get_random_animal():
    functions = [
        get_dog_image_url,
        get_fox_image_url,
        get_duck_image_url,
        get_cat_image_url,
        get_panda_image_url,
        get_red_panda_image_url,
        get_koala_image_url
    ]

    return random.choice(functions)()
@bot.command()
async def animal(ctx):
    await ctx.send(get_random_animal())
bot.run(token)
