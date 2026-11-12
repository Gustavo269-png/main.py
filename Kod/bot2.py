import discord
from discord.ext import commands
import yt_dlp
import asyncio
import os, random

# 1º: Cria as permissões e o BOT
intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix='!', intents=intents)

# 2º: Configurações do YouTube e FFmpeg
YTDL_OPTIONS = {
    'format': 'bestaudio/best',
    'noplaylist': True,
    'quiet': False,
    'default_search': 'ytsearch',
    'source_address': '0.0.0.0',
    'extractor_args': {
        'youtube': {
            'player_client': ['tv', 'android']
        }
    }
}

FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 -nostdin',
    'options': '-vn',
}

ytdl = yt_dlp.YoutubeDL(YTDL_OPTIONS)

# 3º: Eventos
@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')

# --- CONFIGURAÇÃO E COMANDOS DE MEME ---
LISTA_MEMES = {
    "1": {"arquivo": "cinema.webp", "nome": "Absolute Cinema ✋😐🤚"},
    "2": {"arquivo": "speed.png", "nome": "IShowSpeed"},
    "3": {"arquivo": "lebron.png", "nome": "LeBron James"},
    "4": {"arquivo": "benicio.png", "nome": "Benício"},
    "5": {"arquivo": "aura.png", "nome": "Aura"},
    "6": {"arquivo": "mandy.png", "nome": "Mandy"},
    "7": {"arquivo": "sinixtro.png", "nome": "Sinixtro"},
}

async def enviar_meme(ctx, numero):
    if numero not in LISTA_MEMES:
        return await ctx.send(f"❌ O meme `{numero}` não existe! Digite `!memes` para ver a lista.")
        
    dados = LISTA_MEMES[numero]
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_imagem = os.path.join(pasta_atual, "imagem.py", dados["arquivo"])
    
    with open(caminho_imagem, "rb") as f:
        picture = discord.File(f)
        await ctx.send(f"**{dados['nome']}**", file=picture)

@bot.command(aliases=["ajuda", "listamemes"])
async def memes(ctx):
    """Mostra a lista completa de memes disponíveis"""
    embed = discord.Embed(
        title="📜 Lista de Memes Disponíveis",
        description="Digite o comando correspondente no chat para enviar:",
        color=discord.Color.gold()
    )
    
    texto_lista = "`!meme` ➔ Meme aleatório 🎲\n"
    for numero, dados in LISTA_MEMES.items():
        texto_lista += f"`!meme{numero}` ➔ {dados['nome']}\n"
        
    embed.add_field(name="Comandos", value=texto_lista, inline=False)
    await ctx.send(embed=embed)

@bot.command()
async def meme(ctx):
    """Envia um meme aleatório da lista"""
    numero_sorteado = random.choice(list(LISTA_MEMES.keys()))
    await enviar_meme(ctx, numero_sorteado)

@bot.command()
async def meme1(ctx):
    await enviar_meme(ctx, "1")

@bot.command()
async def meme2(ctx):
    await enviar_meme(ctx, "2")

@bot.command()
async def meme3(ctx):
    await enviar_meme(ctx, "3")

@bot.command()
async def meme4(ctx):
    await enviar_meme(ctx, "4")

@bot.command()
async def meme5(ctx):
    await enviar_meme(ctx, "5")

@bot.command()
async def meme6(ctx):
    await enviar_meme(ctx, "6")

@bot.command()
async def meme7(ctx):
    await enviar_meme(ctx, "7")

# --- COMANDOS DE MÚSICA ---

@bot.command()
async def join(ctx):
    """Faz o bot entrar no canal de voz"""
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        if ctx.voice_client:
            await ctx.voice_client.move_to(channel)
        else:
            await channel.connect()
    else:
        await ctx.send("Você precisa estar em um canal de voz!")

@bot.command()
async def leave(ctx):
    """Faz o bot sair do canal de voz"""
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("Saí do canal de voz!")
    else:
        await ctx.send("Eu não estou em nenhum canal de voz.")

@bot.command()
async def teste(ctx):
    """Gera um bip de 3 segundos direto pelo FFmpeg para testar o som"""
    if not ctx.voice_client:
        if ctx.author.voice:
            await ctx.author.voice.channel.connect()
        else:
            return await ctx.send("Entre em uma call primeiro!")
            
    if ctx.voice_client.is_playing():
        ctx.voice_client.stop()

    def terminou(erro):
        print(f"Status do FFmpeg no teste: {erro}")

    player = discord.FFmpegPCMAudio("sine=frequency=440:duration=3", before_options="-f lavfi")
    ctx.voice_client.play(player, after=terminou)
    await ctx.send("🔊 Tocando bip de teste de 3 segundos...")

@bot.command()
async def play(ctx, *, url):
    """Toca uma música a partir de um link ou termo de pesquisa"""
    if not ctx.voice_client:
        if ctx.author.voice:
            await ctx.author.voice.channel.connect()
        else:
            return await ctx.send("Você precisa estar em um canal de voz primeiro!")

    if ctx.voice_client.is_playing():
        ctx.voice_client.stop()

    await ctx.send("🔍 Buscando e processando o áudio... Aguarde.")

    loop = asyncio.get_event_loop()
    try:
        if not url.startswith("http"):
            url = f"ytsearch:{url}"
            
        data = await loop.run_in_executor(None, lambda: ytdl.extract_info(url, download=False))
        
        if 'entries' in data:
            if not data['entries']:
                return await ctx.send("❌ Nenhuma música encontrada.")
            data = data['entries']
            
        song_url = data['url']
        title = data.get('title', 'Música')

        def terminou_musica(erro):
            print(f"Status do FFmpeg na música: {erro}")

        player = discord.FFmpegPCMAudio(song_url, **FFMPEG_OPTIONS)
        ctx.voice_client.play(player, after=terminou_musica)
        
        await ctx.send(f"🎶 Tocando agora: **{title}**")

    except Exception as e:
        print(f"Erro detalhado: {e}")
        await ctx.send(f"Erro: `{e}`")

# 4º: Cole seu token entre as aspas abaixo
bot.run("")
