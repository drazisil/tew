"""Reader for the game's `GameSetup` global (MCity_d.exe), the race/lobby setup
that GameSetup_Init fills in.

Addresses and layout come from Ghidra (project debug_clean). `GameSetup` is a
`GameSetup_tData` (0x01408b48, 0xa9c bytes); GameSetup_Init fills it through
bare DAT_ addresses, so the offsets are authoritative only from the class's
copy constructor (0x006865d0), which walks the whole object:
  - +0x000 dword: size (GAME_SETUP_SIZE); +0x00c GameSetup_tCarData (0xac)
  - +0x0dc GameSetup_tLobbyInfo (0x18); trackID is lobby+8 (0xe4);
    randSeed +0x0c4, conn +0x0f4, localCar +0x228, numCars +0x238,
    numPlayerCars +0x23c, numOpponentRaceCars +0x248 (scalars named from the
    SyncTest_PrintGameSetup DAT_ addresses; the copy constructor only moves
    them as opaque dword runs)
  - +0x258: GameSetup_tCarData[12], 0xac apart; +0xa68: startingLineup[12]
  - GameSetup_tCarData ends with a tCarIDs at +0x84 (0x28 bytes: dbID, bpt,
    skin, driver model/colours, flags, decal). It is one car's IDs, not a
    table: the per-car "table" is GameSetup.cars[12] itself.
  - GameSetup_tCarData starts with the driver name (11 chars + NUL: the copy
    constructor moves it as 4+4+2+1 bytes, SyncTest prints it with %s).
  - nofront.ini (the `-nofront` debug start, NOFRONT_Init) is this struct
    persisted: each key below maps to one field, read at start and written
    back. [game] racemode/rounds/nodamage/handicapped/difficulty, [track]
    laps/backward/mirrored/night/weather, [cars] numai/traffic.
  - The user's graphics options are a separate global (GameOptions), not read
    here. numLaps / backwardRace / mirrored are accessor methods, not fields.
"""

from __future__ import annotations

import signal
from typing import Callable, NamedTuple

from tew.automation.events import AutomationEventEmitter
from tew.logger import logger

GAME_SETUP = 0x01408B48
GAME_SETUP_SIZE = 0xA9C

_SIZE = 0x000                      # dword: GAME_SETUP_SIZE, set by GameSetup_Init
_RAND_SEED = 0x0C4                 # DAT_01408c0c
_RACE_MODE = 0x0DC                 # lobby.raceMode: nofront.ini [game] racemode
_TRACK_ID = 0x0E4                  # DAT_01408c2c
_CONN = 0x0F4                      # DAT_01408c3c
# nofront.ini keys (read and written by NOFRONT_Init, 0x0068c590), [section] key.
_ROUNDS = 0x178                    # [game] rounds
_LAPS = 0x17C                      # [track] laps
_BACKWARD = 0x180                  # [track] backward
_MIRRORED = 0x184                  # [track] mirrored
_NIGHT = 0x188                     # [track] night
_WEATHER = 0x18C                   # [track] weather
_NO_DAMAGE = 0x190                 # [game] nodamage
_TRAFFIC = 0x194                   # [cars] traffic
_NUM_AI = 0x198                    # [cars] numai
_HANDICAPPED = 0x19C               # [game] handicapped
_DIFFICULTY = 0x214                # [game] difficulty
_LOCAL_CAR = 0x228                 # DAT_01408d70
_NUM_CARS = 0x238                  # DAT_01408d80
_NUM_PLAYER_CARS = 0x23C           # DAT_01408d84
_NUM_OPPONENT_RACE_CARS = 0x248    # DAT_01408d90
_CARS = 0x258                      # DAT_01408da0
_CAR_STRIDE = 0xAC
_MAX_CARS = 12
_IDS = 0x84                        # tCarIDs: dbID, bpt, skin dwords (0x28 bytes)
_DRIVER_LEN = 12                   # tCarData's name field, NUL-terminated
_STARTING_LINEUP = 0xA68           # DAT_014095b0, 12 dwords

Reader = Callable[[int, int], bytes]    # rd(addr, n); raises ValueError if addr is out of range


class CarIDs(NamedTuple):
    """The first three dwords of a tCarIDs: GetDBID, GetBPT, GetSkin."""
    db_id: int
    bpt: int
    skin: int


class GameSetupSnapshot(NamedTuple):
    size: int
    rand_seed: int
    race_mode: int
    track_id: int
    conn: int
    rounds: int
    laps: int
    backward: int
    mirrored: int
    night: int
    weather: int
    no_damage: int
    traffic: int
    num_ai: int
    handicapped: int
    difficulty: int
    local_car: int
    num_cars: int
    num_player_cars: int
    num_opponent_race_cars: int
    drivers: tuple[str, ...]
    car_ids: tuple[CarIDs, ...]
    starting_lineup: tuple[int, ...]


class GuestGameSetupReader:
    def __init__(self, rd: Reader, base: int = GAME_SETUP) -> None:
        self._rd = rd
        self._base = base

    def _i32(self, off: int) -> int:
        return int.from_bytes(self._rd(self._base + off, 4), "little", signed=True)

    def snapshot(self) -> GameSetupSnapshot:
        """Raises ValueError if the global is outside guest memory, or if
        numCars is not in 0..12 (the struct is not initialised yet, or the
        layout above is wrong): a bad count is never clamped."""
        num_cars = self._i32(_NUM_CARS)
        if not 0 <= num_cars <= _MAX_CARS:
            raise ValueError(f"GameSetup.numCars={num_cars} not in 0..{_MAX_CARS}")
        drivers = tuple(
            self._rd(self._base + _CARS + i * _CAR_STRIDE, _DRIVER_LEN)
            .partition(b"\0")[0].decode("ascii", "replace")
            for i in range(num_cars))
        def u32(off: int) -> int:
            return int.from_bytes(self._rd(self._base + off, 4), "little")

        car_ids = tuple(
            CarIDs(*(u32(_CARS + i * _CAR_STRIDE + _IDS + 4 * k) for k in range(3)))
            for i in range(num_cars))
        return GameSetupSnapshot(
            size=self._i32(_SIZE),
            rand_seed=self._i32(_RAND_SEED),
            race_mode=self._i32(_RACE_MODE),
            track_id=self._i32(_TRACK_ID),
            conn=self._i32(_CONN),
            rounds=self._i32(_ROUNDS),
            laps=self._i32(_LAPS),
            backward=self._i32(_BACKWARD),
            mirrored=self._i32(_MIRRORED),
            night=self._i32(_NIGHT),
            weather=self._i32(_WEATHER),
            no_damage=self._i32(_NO_DAMAGE),
            traffic=self._i32(_TRAFFIC),
            num_ai=self._i32(_NUM_AI),
            handicapped=self._i32(_HANDICAPPED),
            difficulty=self._i32(_DIFFICULTY),
            local_car=self._i32(_LOCAL_CAR),
            num_cars=num_cars,
            num_player_cars=self._i32(_NUM_PLAYER_CARS),
            num_opponent_race_cars=self._i32(_NUM_OPPONENT_RACE_CARS),
            drivers=drivers,
            car_ids=car_ids,
            starting_lineup=tuple(self._i32(_STARTING_LINEUP + 4 * i) for i in range(_MAX_CARS)),
        )


def install_game_setup_signal(mem, emitter: AutomationEventEmitter) -> None:
    """Emit `game_setup` (the GameSetupSnapshot fields) on SIGUSR1: `kill -USR1
    <pid>`. GameSetup is at a fixed address, so it can be read from the host
    whenever asked, with no logpoint. The read is not synchronised with the CPU
    thread, so a snapshot taken mid-update can be torn."""

    def on_signal(signum, frame):
        try:
            snap = GuestGameSetupReader(mem.read_bytes).snapshot()
        except ValueError as e:
            logger.error("automation", f"game_setup: {e}")
            return
        emitter.emit("game_setup", **snap._asdict())

    signal.signal(signal.SIGUSR1, on_signal)
