
"""Where most core functionality resides."""

from discord import ApplicationContext, TextChannel

from data.database_handler import CommitResult
from data.database_entries import (
    roleplay_repo, 
    location_repo, 
    character_repo, 
    route_repo)
from libraries.classes import Roleplay
from libraries.embed_templates import ErrorEmbeds


async def in_text_channel(ctx: ApplicationContext) -> bool:

    if not isinstance(ctx.channel, TextChannel):
        embed = ErrorEmbeds.non_text_channel()
        await ctx.respond(embed = embed, ephemeral = True)
        return False
    
    return True

async def in_prox_rp(ctx: ApplicationContext) -> bool:

    if await roleplay_repo.exists(ctx.guild_id) != CommitResult.SUCCESS:
        embed = ErrorEmbeds.non_prox_rp()
        await ctx.respond(embed = embed, ephemeral = True)
        return False

    return True

async def is_administrator(ctx: ApplicationContext) -> bool: 
    
    if not ctx.channel.permissions_for(ctx.author).administrator:
        embed = ErrorEmbeds.non_admin()
        await ctx.respond(embed = embed, ephemeral = True)
        return False

    return True

async def in_location(ctx: ApplicationContext) -> bool:

    if await location_repo.exists(ctx.channel_id) != CommitResult.SUCCESS:
        embed = ErrorEmbeds.non_location()
        await ctx.respond(embed = embed, ephemeral = True)
        return False
    
    return True

async def in_char_channel(ctx: ApplicationContext) -> bool:

    if await character_repo.exists(ctx.channel_id) != CommitResult.SUCCESS:
        embed = ErrorEmbeds.non_character()
        await ctx.respond(embed = embed, ephemeral = True)
        return False
    
    return True

async def has_locations(ctx: ApplicationContext) -> bool:
    
    rp = await Roleplay.load(ctx.guild_id)
    if rp is None:
        return False
    
    if await rp.location_count < 1:
        embed = ErrorEmbeds.no_locations()
        await ctx.respond(embed = embed, ephemeral = True)
        return False
    
    return True
