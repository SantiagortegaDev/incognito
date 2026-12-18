import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()

intents = discord.Intents.default()

bot = commands.Bot(command_prefix=None, intents=None)

class checkcontainer(discord.ui.LayoutView):    
    container1 = discord.ui.Container(
        discord.ui.TextDisplay(content="-# Now everyone knows but no one knows you..."),
    )

class noadmin(discord.ui.LayoutView):    
    container1 = discord.ui.Container(
        discord.ui.TextDisplay(content="-# Hey, i don't have you in the admins list"),
    )

class configsaved(discord.ui.LayoutView):    
    container1 = discord.ui.Container(
        discord.ui.TextDisplay(content="-# It is a pleasure doing business with you"),
    )

class confess(discord.ui.Modal, title="Confess"):
    discord.ui.TextDisplay(content="**What's that little secret?**\n-# include all the details")
    secret=discord.ui.TextInput(label=None, style=discord.TextStyle.long, required=True, placeholder="Yesterday when i...")
    discord.ui.TextDisplay(content="-# This confession is completely anonymous and cannot be deleted\n-# We don't save any of your personal data (like ID or username)")

    async def on_submit(self, interaction: discord.Interaction):
        #hey future me, here lack the confession send super complicated system
        await interaction.response.send_message(
            view=checkcontainer(), ephemeral=True
        )

class config(discord.ui.Modal, title="Config"):
    discord.ui.TextDisplay(content="**Select the confessions channel**")
    channel=discord.ui.Label(text=None, component=discord.ui.ChannelSelect(placeholder="Hey, select here"))
    discord.ui.TextDisplay(content="**Select the style**\n-# for the confessions")
    style=discord.ui.RadioGroup(
        discord.RadioGroupOption(label="Plain Text in container", description="-# boring", value="plaintext"),
        discord.RadioGroupOption(label="Like a Quote", description="-# more epic", value="quote")
    )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            view=checkcontainer(), ephemeral=True
        )


@bot.event
async def setup_hook():
    await bot.tree.sync()


@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")


@bot.tree.command(name="confess", description="Tell your dark secret")
async def confess(interaction: discord.Interaction):
    await interaction.response.send_modal(confess())

@bot.tree.command(name="config", description="the incognito config")
async def confess(interaction: discord.Interaction):
    if interaction.user.guild_permissions.administrator == True:
      await interaction.response.send_modal(config())
    else:
       await interaction.response.send_message(noadmin())   

#i'm getting out of ideas for original env names
bot.run(os.getenv("AURADISCORDTOKEN"))