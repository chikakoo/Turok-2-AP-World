import argparse
import asyncio
import pymem
import logging
import json
import zipfile
from .ap_memory_constants import APStatus, APMessageType, APDeathType, DEATH_TYPE_MESSAGES, APMemoryOffset
from CommonClient import server_loop, gui_enabled
from ..items import map_ap_item_to_game
from ..options import RemoteTrapSetting
from NetUtils import ClientStatus, JSONMessagePart
from pathlib import Path
from Utils import async_start
from typing import Any

# Use UTs context if using UT, else use CommonContext
tracker_loaded = False
try:
    from worlds.tracker.TrackerClient import (
        TrackerGameContext as SuperContext,
        TrackerCommandProcessor as SuperCommandProcessor)
    tracker_loaded = True
except ModuleNotFoundError:
    from CommonClient import CommonContext as SuperContext, ClientCommandProcessor as SuperCommandProcessor

logger = logging.getLogger("Client")

MAP_ID_TO_MAP_DATA = {
    # Hub
    6000: { "level": "Hub", "map": "", "section": "" },

    # Level 1
    5100: { "level": "Level 1", "map": "1-1", "section": "" },
    5200: { "level": "Level 1", "map": "1-2a", "section": "" },
    5300: { "level": "Level 1", "map": "1-3", "section": "Front" },
    5201: { "level": "Level 1", "map": "1-2b", "section": "" },
    5301: { "level": "Level 1", "map": "1-3", "section": "Back" },
    5500: { "level": "Level 1", "map": "1-4", "section": "" },
    5400: { "level": "Level 1", "map": "1-5", "section": "" },
    5600: { "level": "Level 1", "map": "1-6", "section": "" },
    5700: { "level": "Level 1", "map": "1-7", "section": "" },
    5800: { "level": "Level 1", "map": "1-8", "section": "" },
    5900: { "level": "Level 1", "map": "1-9", "section": "Catwalks" },
    5901: { "level": "Level 1", "map": "1-9", "section": "End" },

    # Level 2
    12500: { "level": "Level 2", "map": "2-1", "section": "" },
    12600: { "level": "Level 2", "map": "2-2", "section": "" },
    12700: { "level": "Level 2", "map": "2-3", "section": "" },
    12800: { "level": "Level 2", "map": "2-4", "section": "" },
    12900: { "level": "Level 2", "map": "2-5", "section": "Main" },
    12901: { "level": "Level 2", "map": "2-5", "section": "River" },
    13000: { "level": "Level 2", "map": "2-6a", "section": "" },
    13001: { "level": "Level 2", "map": "2-6b", "section": "" },
    13300: { "level": "Level 2", "map": "2-GY1", "section": "" },
    13002: { "level": "Level 2", "map": "2-6c", "section": "" },
    13100: { "level": "Level 2", "map": "2-7", "section": "" },
    13400: { "level": "Level 2", "map": "2-GY2", "section": "" },
    13200: { "level": "Level 2", "map": "2-8", "section": "" },
    13500: { "level": "Level 2", "map": "2-GY3", "section": "" },

    # Level 3
    6100: { "level": "Level 3", "map": "3-1", "section": "" },
    6900: { "level": "Level 3", "map": "3-A1", "section": "" },
    6200: { "level": "Level 3", "map": "3-2", "section": "" },
    6300: { "level": "Level 3", "map": "3-3", "section": "" },
    6400: { "level": "Level 3", "map": "3-4", "section": "" },
    7000: { "level": "Level 3", "map": "3-A2", "section": "" },
    6500: { "level": "Level 3", "map": "3-5", "section": "" },
    6600: { "level": "Level 3", "map": "3-6", "section": "" },
    6700: { "level": "Level 3", "map": "3-7", "section": "" },
    7100: { "level": "Level 3", "map": "3-A3", "section": "" },
    6800: { "level": "Level 3", "map": "3-8", "section": "" },

    # Level 4
    9800: { "level": "Level 4", "map": "4-1", "section": "" },
    9900: { "level": "Level 4", "map": "4-2", "section": "" },
    10000: { "level": "Level 4", "map": "4-3", "section": "" },
    10100: { "level": "Level 4", "map": "4-4", "section": "" },
    10600: { "level": "Level 4", "map": "4-V1", "section": "" },
    10200: { "level": "Level 4", "map": "4-5", "section": "" },
    10700: { "level": "Level 4", "map": "4-V2", "section": "" },
    10300: { "level": "Level 4", "map": "4-6a", "section": "" },
    10400: { "level": "Level 4", "map": "4-7", "section": "" },
    10500: { "level": "Level 4", "map": "4-8", "section": "" },
    10800: { "level": "Level 4", "map": "4-V3", "section": "" },
    10301: { "level": "Level 4", "map": "4-6b", "section": "" },
    100: { "level": "Level 4", "map": "4-6b", "section": "" },

    # Level 5
    12400: { "level": "Level 5", "map": "5-1", "section": "" },
    8400: { "level": "Level 5", "map": "5-2", "section": "" },
    8500: { "level": "Level 5", "map": "5-3", "section": "" },
    8600: { "level": "Level 5", "map": "5-4", "section": "" },
    8700: { "level": "Level 5", "map": "5-5", "section": "" },
    8800: { "level": "Level 5", "map": "5-6", "section": "" },
    8900: { "level": "Level 5", "map": "5-7", "section": "" },
    9000: { "level": "Level 5", "map": "5-8", "section": "" },
    9400: { "level": "Level 5", "map": "5-E1", "section": "" },
    9100: { "level": "Level 5", "map": "5-9", "section": "Start" },
    9101: { "level": "Level 5", "map": "5-9", "section": "End" },
    9500: { "level": "Level 5", "map": "5-E2", "section": "" },
    9600: { "level": "Level 5", "map": "5-E3", "section": "" },
    9300: { "level": "Level 5", "map": "5-MC", "section": "" },
    9200: { "level": "Level 5", "map": "5-10", "section": "" },

    # Level 6
    11400: { "level": "Level 6", "map": "6-Hub", "section": "" },
    11500: { "level": "Level 6", "map": "6-1", "section": "" },
    11600: { "level": "Level 6", "map": "6-2a", "section": "" },
    11700: { "level": "Level 6", "map": "6-2b", "section": "" },
    11800: { "level": "Level 6", "map": "6-3a", "section": "" },
    11900: { "level": "Level 6", "map": "6-3b", "section": "" },
    12000: { "level": "Level 6", "map": "6-4a", "section": "" },
    12100: { "level": "Level 6", "map": "6-4b", "section": "" },
    12200: { "level": "Level 6", "map": "6-4c", "section": "" },
    12300: { "level": "Level 6", "map": "6-4d", "section": "" },

    # Oblivion
    7800: { "level": "Level 1", "map": "1-O", "section": "" },
    7900: { "level": "Level 2", "map": "2-O", "section": "" },
    8000: { "level": "Level 3", "map": "3-O", "section": "" },
    8100: { "level": "Level 4", "map": "4-O", "section": "" },
    8200: { "level": "Level 5", "map": "5-O", "section": "" },
    8300: { "level": "Level 6", "map": "6-O", "section": "" }
}

class Turok2CommandProcessor(SuperCommandProcessor):
    def __init__(self, ctx): 
        super().__init__(ctx)

    def _cmd_deathlink(self):
        """Toggle deathlink from the client."""
        if isinstance(self.ctx, Turok2Context):
            self.ctx.deathlink_client_override = True
            self.ctx.deathlink_just_toggled = True
            self.ctx.deathlink_enabled = not self.ctx.deathlink_enabled
            async_start(self.ctx.update_death_link(self.ctx.deathlink_enabled), name="Update Deathlink")
            self.ctx.logger.info(f"Deathlink {"enabled" if self.ctx.deathlink_enabled else "disabled"}.")

class Turok2Context(SuperContext):
    tags = {"AP"}
    game = "Turok 2"
    command_processor = Turok2CommandProcessor
    logger = logger
    
    highest_processed_index = 0
    current_map_id: int  # Server state set by the client

    def __init__(self, server_address, password):
        super().__init__(server_address, password)
        self.current_map_id = ""
        self.highest_pending_items_index = -1
        self.skip_pending_traps = False
        self.deathlink_enabled = False
        self.deathlink_pending = False
        self.deathlink_just_toggled = False
        self.deathlink_client_override = False
        self.ap_connected = False
        self.game_connected = False # Really, it's when AP Base isn't found
        self.last_connected_validation_seed = 0

        # 1: Our starting inventory is handled remotely
        # 0: We do NOT get sent items from our own world (as we'd get dups)
        # 1: We get items sent to us from other worlds
        self.items_handling = 0b101        
        
    async def server_auth(self, password_requested: bool = False) -> None:
        if password_requested and not self.password:
            await super().server_auth(password_requested)
        await self.get_username()
        await self.send_connect(game=self.game)

    async def connection_closed(self):
        """ When the connection is closed, clear the flag so we stop processing outgoing items. """
        await super(Turok2Context, self).connection_closed()
        self.ap_connected = False
        
    # ======================
    # Game integration below
    # ======================

    # Currently on version 7
    pattern = (b"\x4B\x52\x50\x41" + 
        b"\x07\x00\x00\x00" + 
        b"\xAD\x0D\x11\x43" +
        b"\xEF\xBE\x37\x13")
        
    ap_base = None
    pm = None

    def print_message_in_color(self, message: str, color: str) -> None:
        """Prints a message in the given color."""
        message_data: list[JSONMessagePart] = [{
            "type": "color",
            "color": color,
            "text": message
        }]
        self.on_print_json({ "data": message_data })

    def print_warning(self, message: str) -> None:
        """Prints a message in yellow."""
        self.print_message_in_color(message, "yellow")

    def print_error(self, message: str) -> None:
        """Prints a message in red."""
        self.print_message_in_color(message, "red")

    def print_patch_file_error(self, message: str) -> None:
        """Prints a message with the patch file error prefix included."""
        self.print_error(f"PATCH NOT INSTALLED: {message}")

    def handle_patch_file(self) -> None:
        """
        Handles when the client is opened with a provided patch file.
        Includes checking the expected mod version.
        This will always overwrite the rando.kpf in the mods directory.
        """
        try:
            if not self.patch_file:
                return

            ext = self.patch_file.split(".")[len(self.patch_file.split(".")) - 1].lower()
            if ext != "apturok2":
                self.print_patch_file_error(f"Unknown patch file extension: {ext}")
                return
            
            with zipfile.ZipFile(self.patch_file, 'r') as patch_archive:
                if "rando.kpf" not in patch_archive.namelist():
                    self.print_patch_file_error("rando.kpf not found in patch file...")
                    return
                            
                mods_dir = Path(self.exe_path).parent / "mods"
                if not mods_dir.is_dir():
                    self.print_patch_file_error(f"Rando mod not installed at {mods_dir}")
                    return

                mod_version_path = Path(mods_dir / "mod_version.meta")
                if not mod_version_path.is_file():
                    self.print_patch_file_error(f"Rando mod is not installed or is less than 0.7.X. \
                        Expected installation at {mod_version_path}")
                    return

                with open(mod_version_path, "r") as mods_version_file:
                    mod_version = mods_version_file.readline().strip()
                    if mod_version != "0.7.X": # TODO: put this into a constant somewhere to easily modify
                        self.print_patch_file_error(f"Expected rando mod version 0.7.X; found {mod_version}")
                        return
                    
                patch_archive.extract("rando.kpf", path=mods_dir)
        except:
            self.print_patch_file_error("An unexpected error occurred while patching.")
    
    async def connect_to_game_async(self):
        """
        Connects to the exe_name. If it fails, it sleeps for
        5 seconds before trying again.
        """
        # When this is called, it means the game isn't connected
        self.game_connected = False

        logger.info(f"Connecting to Turok 2...")
        while True:
            try:
                self.pm = pymem.Pymem(self.exe_name)
                logger.info(f"Found Turok 2 process...")
                return
            except UnicodeDecodeError:
                self.print_error("Decoding error detected. You may need to close any processes not containing UTF-8 characters.")
                await asyncio.sleep(5)
            except Exception:
                await asyncio.sleep(5)
                
    async def scan_for_ap_base_async(self):
        """
        Scans the process for the AP memory block.
        
        If there is an ap_base defined, it will see if it's still valid and will use that instead.
        
        Otherwise, does the scan. If it fails more than 5 times, it will attempt to reconnect
        to the game to prevent a scenerio where it's connected to a non-existent process.
        """
        # When this is called, it means the game isn't connected
        self.game_connected = False

        # Try last known address first
        if self.ap_base is not None and self.is_ap_block_valid():
            print(f"Reusing AP block at {hex(self.ap_base)}")
            self.on_game_connected()
            return self.ap_base
            
        attempt = 0
        while True:
            try:
                self.ap_base = pymem.pattern.pattern_scan_all(
                    self.pm.process_handle,
                    self.pattern
                )
                
                if not self.ap_base or not self.is_ap_block_valid():
                    raise
                
                self.on_game_connected()
                print(f"Found AP block at {hex(self.ap_base)}")
                logger.info("Connected to game process!")
                
                return self.ap_base
                    
            except Exception:
                attempt += 1
                if attempt > 5:
                    self.print_warning("Connected to the exe, but didn't find the AP memory block. Please check that the mod and AP world are compatible versions. This can also happen if the intro cutscene plays uninterrupted. Retrying...")
                    await self.connect_to_game_async()
                    attempt = 0
                
                await asyncio.sleep(5)

    def on_game_connected(self) -> None:
        """
        Sets the game_connected property and clears the death link flags in the game so we don't
        send/receive any that took place while we were offline.

        Also marks the pending items flag as false, so we know to skip any traps we received if necessary.
        """
        self.highest_pending_items_index = -1
        self.reset_deathlink_flags()
        self.game_connected = True
        
    def reset_deathlink_flags(self) -> None:
        """
        Resets the death link flags to clear pending death links sent from the game and received from the server.
        """
        self.deathlink_pending = False
        self.write_int(APMemoryOffset.SEND_DEATH_TYPE, APDeathType.AP_DEATH_NONE) 
        self.write_int(APMemoryOffset.RECEIVED_DEATH, 0)
                
    def is_ap_block_valid(self) -> bool:
        """
        Checks that the AP block is valid by validating our header, and status values.
        
        If they are not valid, we need to connect and scan again because the struct may 
        have moved or the game may have closed.
        """
        try:
            return (self.read_int(APMemoryOffset.MAGIC) == 0x4150524B and
                self.read_int(APMemoryOffset.VERSION) == 7 and
                self.read_int(APMemoryOffset.SIGNATURE1) == 0x43110DAD and
                self.read_int(APMemoryOffset.SIGNATURE2) == 0x1337BEEF and
                self.read_int(APMemoryOffset.IN_STATUS) in (
                    APStatus.AP_READY.value,
                    APStatus.AP_PROCESSING.value
                ) and 
                self.read_int(APMemoryOffset.OUT_STATUS) in (
                    APStatus.AP_READY.value,
                    APStatus.AP_PROCESSING.value
                )
            )
        except Exception:
            return False

    def validate_seed(self) -> bool:
        """
        Validates the seed and returns False if it does not match what we expect.
        """
        try:
            return self.read_int(APMemoryOffset.VALIDATION_SEED) == self.last_connected_validation_seed
        except Exception:
            return False

    def read_int(self, offset: APMemoryOffset) -> int:
        """
        Helper to read the int for the given offset.
        """
        return self.pm.read_int(self.ap_base + getattr(offset, "value", offset))

    def write_int(self, offset: APMemoryOffset, value) -> None:
        """
        Helper to write an int to the given offset.
        """
        offset = getattr(offset, "value", offset)
        value = getattr(value, "value", value)
        self.pm.write_int(self.ap_base + offset, value)

    async def bridge_loop_async(self) -> None:
        """
        This is the main execution loop.
        Each loop, checks if the AP block is not valid, throw an exception and try to connect again.
        Tries to process outgoing messages, death links, and goals.
        """
        self.handle_patch_file()

        await self.connect_to_game_async()
        self.ap_base = await self.scan_for_ap_base_async()
        self.deathlink_pending = False # Don't queue up death links if the game isn't connected
        
        while True:
            try:
                if self.disconnected_intentionally or not self.ap_connected:
                    await asyncio.sleep(0.5)
                    continue

                if not self.is_ap_block_valid():
                    self.game_connected = False
                    raise Exception("AP block disappeared")

                if self.last_connected_validation_seed == 0:
                    await asyncio.sleep(0.5)
                    continue

                if not self.validate_seed():
                    self.print_warning("Unmatching seed detected. Are you using the correct patch file?")
                    self.print_warning(f"Expected seed: {self.last_connected_validation_seed}")
                    self.print_warning("Trying again in 15 seconds...")
                    self.deathlink_pending = False # Don't queue up death links if the seed is invalid
                    await asyncio.sleep(15)
                    continue

                self.handle_ping()
                await self.check_goal_async()
                await self.process_incoming_async() # Send the game pending items
                await self.process_outgoing_async() # Game sending us checks
                await self.process_current_map_async() # Send current map to trackers
                await self.process_death_links_async()

                await asyncio.sleep(0.1)

            except Exception:
                self.print_warning("Lost connection to game. Reconnecting...")
                await asyncio.sleep(5) # If the game was closed, let it close completely

                while True:
                    try:
                        self.highest_pending_items_index = -1
                        await self.connect_to_game_async()
                        self.ap_base = await self.scan_for_ap_base_async()
                        logger.info("Reconnected successfully.")
                        break
                    except Exception:
                        print("Reconnect failed, retrying...")
                        await asyncio.sleep(3)

    def handle_ping(self) -> None:
        """If the game pinged the client, acknowledge it."""
        if self.read_int(APMemoryOffset.PING_PENDING) != 0:
            self.write_int(APMemoryOffset.PING_PENDING, 0)
                        
    async def check_goal_async(self) -> None:
        """
        The game will keep track of the goal and set it when reached.
        """
        if self.ap_connected and not self.finished_game and self.read_int(APMemoryOffset.OUT_GOAL_REACHED) > 0:
            await self.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])
            self.finished_game = True
        
    async def process_incoming_async(self):
        """
        The client will have every item received in the order it's received in self.items_received.
        Here, we use the highest processed index to get all the new items we need to get, and
        process them one at a time, incrementing the index for each one.
        """
        # Clamp it so we can't accidently go out of range
        self.highest_processed_index = min(
            self.read_int(APMemoryOffset.OUT_LAST_PROCESSED_ITEM_IDX),
            len(self.items_received)
        )
        new_items = self.items_received[self.highest_processed_index:]
        if self.highest_pending_items_index == -1:
            self.highest_pending_items_index = len(self.items_received) - 1

        for index, item in enumerate(new_items, start=self.highest_processed_index):
            # If we're suddenly not connected, exit out
            if not self.game_connected:
                raise Exception("Game not connected")

            msg_type, msg_data = map_ap_item_to_game(item.item)
            if not self.send_next_item(msg_type, msg_data, index):
                break
            
            print(f"Processed index: {self.highest_processed_index}")
            
    def send_next_item(self, msg_type: int, data: int, current_index: int) -> bool:
        """
        Sends a message to the game by:
        - Checking the IN_STATUS - if not AP_READY, do nothing, as the game is currently processing one
        - Writing the IN_TYPE and IN_DATA, so the game knows the type and what value to use
        - Writing the highest processed index to IN_LAST_PROCESSED_ITEM_IDX so the game can update its index
        - Writing the IN_STATUS to AP_PROCESSING so the game knows to process what we just gave it

        If there are pending traps, it will only set the IN_LAST_PROCESSED_ITEM_IDX.
        """
        if self.read_int(APMemoryOffset.IN_STATUS) != APStatus.AP_READY.value:
            return False

        self.highest_processed_index += 1

        if current_index <= self.highest_pending_items_index and \
            self.skip_pending_traps and \
            msg_type == APMessageType.AP_IN_MSGTYPE_GET_TRAP.value:
            self.write_int(APMemoryOffset.IN_LAST_PROCESSED_ITEM_IDX, self.highest_processed_index)
        else:
            self.write_int(APMemoryOffset.IN_TYPE, msg_type)
            self.write_int(APMemoryOffset.IN_DATA, data)
            self.write_int(APMemoryOffset.IN_LAST_PROCESSED_ITEM_IDX, self.highest_processed_index)
            self.write_int(APMemoryOffset.IN_STATUS, APStatus.AP_PROCESSING)
        
        return True
        
    async def process_outgoing_async(self) -> None:
        """
        Process a message from the game by:
        - Checking the OUT_STATUS - if not AP_PROCESSING, do nothing, as the game hasn't sent anything.
        - Also do nothing if AP is no longer connected, or we may not process that the item was sent.
        - Writing the OUT_DATA so we have the data the game sent us.
        - Doing something based on the type
          - This will eventually send the info to AP that the check was received.
        - Setting AP_READY to OUT_STATUS to let the game know it can send something else.
        """
        if self.read_int(APMemoryOffset.OUT_STATUS) != APStatus.AP_PROCESSING.value or not self.ap_connected:
            return
        
        msg_data = self.read_int(APMemoryOffset.OUT_DATA)
        self.locations_checked.add(msg_data)
        try:
            await self.check_locations([msg_data])
        except Exception:
            self.print_error(f"Could not send location id (is the server down or not responding?): {msg_data}")
            return
            
        # We succeeded in processing the message, so mark the block ready for the next message
        self.write_int(APMemoryOffset.OUT_STATUS, APStatus.AP_READY)

    async def process_current_map_async(self) -> None:
        """
        Grabs the current map id and sends a message to trackers with the matching level name if it changed.
        """
        current_map_id = self.read_int(APMemoryOffset.CURRENT_MAP_ID)
        if self.current_map_id != current_map_id:
            self.current_map_id = current_map_id

            current_map_data = MAP_ID_TO_MAP_DATA.get(current_map_id)
            if current_map_data:
                # Send a Bounced message to all trackers connected to the current slot
                message = {
                    "cmd": "Bounce",
                    "slots": [self.slot],
                    "tags": ["Tracker"],
                    "data": {
                        "type": "MapUpdate",
                        "level": current_map_data.get("level"),
                        "map": current_map_data.get("map"),
                        "section": current_map_data.get("section")
                    }
                }
                await self.send_msgs([message])

    async def process_death_links_async(self) -> None:
        """Handles both sending and receiving death links, if enabled."""
        if not self.deathlink_enabled or not self.game_connected:
            return

        if self.deathlink_just_toggled:
            self.reset_deathlink_flags()
            self.deathlink_just_toggled = False
            return

        # Process when the player has died
        cause_of_death = self.read_int(APMemoryOffset.SEND_DEATH_TYPE)
        if cause_of_death != APDeathType.AP_DEATH_NONE.value:
            player_name = self.player_names[self.slot] if self.slot is not None else "Turok"
            message = f"{player_name} {DEATH_TYPE_MESSAGES.get(APDeathType(cause_of_death), "died.")}"
            await self.send_death(message)
            self.write_int(APMemoryOffset.SEND_DEATH_TYPE, APDeathType.AP_DEATH_NONE)

        # Process when others have died
        if self.deathlink_pending:
            self.write_int(APMemoryOffset.RECEIVED_DEATH, 1)
            self.deathlink_pending = False

    def on_package(self, cmd: str, args: dict[str, Any]) -> None:
        """
        On a connection, clear the current map id so trackers can switch to the current map, if any.
        Also sets the validation seed to verify that connected games are using the correct patch file.
        """
        super().on_package(cmd, args) # For UT to respond to network events

        if cmd == "Connected":
            self.current_map_id = ""

            # Get whether we should skip traps
            self.skip_pending_traps = \
                args["slot_data"]["remote_trap_setting"] == RemoteTrapSetting.option_ignore_pending
            
            # Only set deathlink from the slot data if we're not overriding it
            self.deathlink_pending = False
            if not self.deathlink_client_override:
                self.deathlink_enabled = args["slot_data"]["death_link"]
                async_start(self.update_death_link(self.deathlink_enabled))

            self.last_connected_validation_seed = args["slot_data"]["validation_seed"]
            self.ap_connected = True

    def on_deathlink(self, data: dict):
        """If deathlink is enabled, sets the flag to send it to the game."""
        self.deathlink_pending = self.deathlink_enabled and \
            self.game_connected and \
            self.last_connected_validation_seed != 0
        super().on_deathlink(data)

    def make_gui(self):
        """Sets the client's title."""
        ui = super().make_gui() 
        ui.base_title = "Archipelago Turok 2 Client"
        return ui
    
async def main(args: argparse.Namespace, exe_path: str) -> None:
    server = args.connect
    password = args.password

    try:
        with zipfile.ZipFile(args.patch_file, 'r') as patch_archive:
            if "archipelago.json" in patch_archive.namelist():
                manifest = json.loads(patch_archive.read("archipelago.json"))
                if "server" in manifest:
                    server = manifest["server"]
    except Exception as ex:
        logger.warning(f"An unexpected error occurred while parsing the patch file: {ex}")

    ctx = Turok2Context(server, password)
    ctx.exe_path = exe_path
    ctx.exe_name = Path(exe_path).name
    ctx.patch_file = args.patch_file

    if tracker_loaded:
        ctx.run_generator()
    if gui_enabled:
        ctx.run_gui()
    ctx.run_cli()

    ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
    asyncio.create_task(ctx.bridge_loop_async(), name="bridge loop")

    await ctx.exit_event.wait()
    await ctx.shutdown()