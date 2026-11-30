


from discord import ApplicationContext, Interaction, \
    InteractionContextType, ButtonStyle
from discord.ext import commands
from discord.commands import SlashCommandGroup

from libraries.embed_templates import RoleplayEmbeds, LocEmbeds, CharEmbeds
from libraries.classes import Roleplay, Location, Character
from libraries.command_checks import in_prox_rp, in_char_channel, \
    in_location
from data.database_entries import (
    roleplay_repo, RoleplayData,
    location_repo, LocationData)
from libraries.user_interface import Dialogue, send_message, LOGO

class DeleteCommands(commands.Cog):

    delete_group = SlashCommandGroup(
        name = "delete",
        description = "Get rid of Locations, Routes, or Characters. Or the RP itself.",
        contexts = [InteractionContextType.guild],
        checks = [in_prox_rp])

    # @delete_group.command(name = 'path', description = 'Seperate two or more places.')
    # async def path(self, ctx: ApplicationContext, given_place: Option(str, description = 'Which place to start from?', name = 'place', autocomplete = complete_places, required = False)):

    # 	await ctx.defer(ephemeral = True)

    # 	GD = GuildData(ctx.guild_id, load_places = True)
    # 	CM = ChannelManager(GD = GD)

    # 	async def delete_paths(origin_place_name: str):

    # 		origin_place = GD.places[origin_place_name]

    # 		neighbors = origin_place.neighbors
    # 		if not neighbors:
    # 			embed, _ = await mbd(
    # 				'No paths.',
    # 				f'<#{origin_place.channel_ID}> has no paths to delete. It' + \
    # 					" isn't connected to any other places.",
    # 				'So...mission accomplished?')
    # 			await send_message(ctx.respond, embed, ephemeral = True)
    # 			return

    # 		impacted_places = await GD.filter_places(list(neighbors.keys()) + [origin_place_name])
    # 		graph = await GD.to_graph(impacted_places)
    # 		description = f'<#{origin_place.channel_ID}> has these connections'
    # 		graph_image = None

    # 		async def refresh():

    # 			nonlocal graph_image
    # 			full_description = description

    # 			if not view.paths():
    # 				full_description += ':'
    # 			else:
    # 				selected_neighbors = {name : neighbors[name] for name in view.paths()}
    # 				full_description += ", but you'll be deleting the following:" + \
    # 					await GD.format_paths(selected_neighbors)

    # 			path_colors = await format_colors(graph, origin_place_name, view.paths(), 'red')
    # 			graph_image = await GD.to_map(graph, path_colors)

    # 			embed, file = await mbd(
    # 				'Delete paths(s)?',
    # 				full_description,
    # 				'This can only be reversed by remaking them.',
    # 				(graph_image, 'full'))

    # 			return embed, file

    # 		def checks():
    # 			return not view.paths()

    # 		async def submit(interaction: Interaction):

    # 			await loading(interaction)

    # 			nonlocal graph_image

    # 			for neighbor in view.paths():
    # 				await GD.delete_path(origin_place_name, neighbor)

    # 			await GD.save()

    # 			await queue_refresh(interaction.guild)

    # 			deleted_neighbors = await GD.filter_places(view.paths())

    # 			#Inform neighbors occupants and neighbor nodes
    # 			player_embed, _ = await mbd(
    # 				'Hm?',
    # 				f"The path between here and **#{origin_place_name}** just closed.",
    # 				'Just like that...')
    # 			node_embed, _ = await mbd(
    # 				'Path deleted.',
    # 				f'Removed an edge between here and <#{origin_place.channel_ID}>.',
    # 				'You can view the remaining paths with /review paths.')
    # 			for place in deleted_neighbors.values():
    # 				await to_direct_listeners(
    # 					player_embed,
    # 					interaction.guild,
    # 					place.channel_ID,
    # 					occupants_only = True)
    # 				place_channel = get(interaction.guild.text_channels, id = place.channel_ID)
    # 				await place_channel.send(embed = node_embed)

    # 			#Inform edited node occupants
    # 			bold_deleted = await embolden(view.paths())
    # 			player_embed, _ = await mbd(
    # 				'Hm?',
    # 				f"This place just lost access to {bold_deleted}.",
    # 				"Will that path ever be restored?")
    # 			await to_direct_listeners(
    # 				player_embed,
    # 				interaction.guild,
    # 				origin_place.channel_ID,
    # 				occupants_only = True)

    # 			#Inform own node
    # 			deleted_mentions = await format_channels(deleted_neighbors.keys())
    # 			embed, file = await mbd(
    # 				'Path(s) deleted.',
    # 				f'Removed the path(s) to {deleted_mentions}.',
    # 				'You can always make some new ones with /createpath.',
    # 				(graph_image, 'full'))
    # 			node_channel = get(interaction.guild.text_channels, name = origin_place_name)
    # 			await node_channel.send(embed = embed, file = file)

    # 			await no_redundancies(
    # 				(interaction.channel.name == origin_place_name),
    # 				embed,
    # 				interaction,
    # 				file)
    # 			return

    # 		view = DialogueView(refresh, checks)
    # 		await view.add_paths(neighbors)
    # 		await view.add_submit(submit)
    # 		await view.add_cancel()
    # 		embed, file = await refresh()
    # 		await send_message(ctx.respond, embed, view, file, ephemeral = True)

    # 	async def select_menu():

    # 		embed, _ = await mbd(
    # 			'Delete path(s)?',
    # 			"You can delete a path three ways:" + \
    # 				"\n• Call this command inside of a place channel." + \
    # 				"\n• Do `/delete path #place-channel`." + \
    # 				"\n• Select a place from the dropdown below.",
    # 			"This is to select the origin, you'll choose which paths to delete next.")

    # 		async def submit_location(interaction: Interaction):
    # 			await ctx.delete()
    # 			await delete_paths(list(view.places())[0])
    # 			return

    # 		view = DialogueView()
    # 		await view.add_places(GD.places.keys(), singular = True, callback = submit_location)
    # 		await view.add_cancel()
    # 		await send_message(ctx.respond, embed, view)

    # 		return

    # 	if result := await CM.identify_place_channel(ctx, select_menu, given_place):
    # 		await delete_paths(result)

    # 	return

    @delete_group.command(
        name = "roleplay", 
        description = "Delete all RP data and channels. Use with caution.")
    async def roleplay(self, ctx: ApplicationContext):

        rp = await Roleplay.load(ctx.guild_id)
        assert rp is not None

        async def delete_data(interaction: Interaction):

            await rp.delete()
            embed, file = await RoleplayEmbeds.delete.log(rp.data.reference)
            await rp.notify_log(embed, file)

            embed, file = await RoleplayEmbeds.delete.user(
                rp.data.name, rp.data.reference)
            dialogue.show_terminal(embed, file)
            return await dialogue.refresh(interaction)

        embed = RoleplayEmbeds.delete.confirm_delete()

        dialogue = Dialogue(embed)
        delete_button = dialogue.add_button("Delete all data", ButtonStyle.danger)
        delete_button.callback = delete_data
        dialogue.add_close()
    
        return await send_message(
            ctx.interaction, 
            embed, 
            dialogue.view, 
            ephemeral = True)

    @delete_group.command(
        name = "location", 
        description = "Delete a location.",
        checks = [in_location])
    async def location(self, ctx: ApplicationContext):

        rp = await Roleplay.load(ctx.guild_id)
        assert rp is not None
        
        location = await Location.load(ctx.channel_id)
        assert location is not None

        async def delete_location(interaction: Interaction):

            if await location.occupant_count != 0:

                dialogue.show_terminal(
                    LocEmbeds.delete.blocked(location.data.mention))
                return await dialogue.refresh(interaction)

            await interaction.respond("Sure thing!", ephemeral = True)

            await location.delete()
            embed, file = await LocEmbeds.delete.log(
                location.data.name,
                location.data.reference)
            return await rp.notify_log(embed, file)

        embed = LocEmbeds.delete.confirmation(location.data.mention)
        dialogue = Dialogue(embed) 
        submit_button = dialogue.add_button("Delete this location", ButtonStyle.danger)
        submit_button.callback = delete_location

        dialogue.add_close()
        return await send_message(
            ctx.interaction, 
            embed, 
            dialogue.view, 
            ephemeral = True)

    @delete_group.command(
        name = "character", 
        description = "Delete a Character.",
        checks = [in_char_channel])
    async def character(self, ctx: ApplicationContext):

        rp = await Roleplay.load(ctx.guild_id)
        assert rp is not None

        character = await Character.load(ctx.channel_id)
        assert character is not None
        
        async def delete_character(interaction: Interaction):

            await interaction.respond("Sure thing!", ephemeral = True)

            await character.delete()
            embed, file = await CharEmbeds.delete.log(
                character.data.name,
                character.data.reference)
            return await rp.notify_log(embed, file)

        embed = CharEmbeds.delete.confirmation(character.data.mention)
        dialogue = Dialogue(embed)
        submit_button = dialogue.add_button(
            label = "Delete this Character", 
            style = ButtonStyle.danger)
        submit_button.callback = delete_character

        dialogue.add_close()
        return await send_message(
            ctx.interaction,
            embed,
            dialogue.view,
            ephemeral = True)

def setup(prox):
    prox.add_cog(DeleteCommands(prox), override = True)
