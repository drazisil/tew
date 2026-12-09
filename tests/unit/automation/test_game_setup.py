import struct

import pytest

from tew.automation.game_setup import GAME_SETUP, GAME_SETUP_SIZE, GuestGameSetupReader


def _reader(buf: bytearray):
    def rd(addr: int, n: int) -> bytes:
        off = addr - GAME_SETUP
        if off < 0 or off + n > len(buf):
            raise ValueError(f"0x{addr:08x} outside guest memory")
        return bytes(buf[off:off + n])
    return GuestGameSetupReader(rd)


def _setup(num_cars: int) -> bytearray:
    buf = bytearray(GAME_SETUP_SIZE)
    struct.pack_into("<I", buf, 0x000, GAME_SETUP_SIZE)
    struct.pack_into("<i", buf, 0x0C4, 1234)       # randSeed
    struct.pack_into("<i", buf, 0x0E4, 7)          # trackID
    struct.pack_into("<i", buf, 0x228, 1)          # localCar
    struct.pack_into("<i", buf, 0x0DC, 0x13)       # lobby.raceMode
    struct.pack_into("<i", buf, 0x17C, 5)          # laps
    struct.pack_into("<i", buf, 0x198, 3)          # numAI
    struct.pack_into("<i", buf, 0x214, 2)          # difficulty
    struct.pack_into("<i", buf, 0x238, num_cars)
    struct.pack_into("<i", buf, 0x23C, 1)
    for i in range(num_cars):
        buf[0x258 + i * 0xAC:0x258 + i * 0xAC + 6] = f"drv{i}".encode() + b"\0"
    for i in range(num_cars):
        struct.pack_into("<III", buf, 0x258 + i * 0xAC + 0x84, 100 + i, 200 + i, 300 + i)
    for i in range(12):
        struct.pack_into("<i", buf, 0xA68 + 4 * i, 11 - i)
    return buf


def test_snapshot_reads_fields():
    snap = _reader(_setup(3)).snapshot()
    assert snap.size == GAME_SETUP_SIZE
    assert (snap.rand_seed, snap.track_id, snap.local_car) == (1234, 7, 1)
    assert (snap.race_mode, snap.laps, snap.num_ai, snap.difficulty) == (0x13, 5, 3, 2)
    assert snap.car_ids[1] == (101, 201, 301)
    assert snap.drivers == ("drv0", "drv1", "drv2")
    assert snap.starting_lineup == tuple(range(11, -1, -1))


def test_bad_num_cars_raises():
    with pytest.raises(ValueError, match="numCars=13"):
        buf = _setup(0)
        struct.pack_into("<i", buf, 0x238, 13)
        _reader(buf).snapshot()


def test_out_of_range_raises():
    with pytest.raises(ValueError):
        GuestGameSetupReader(lambda a, n: (_ for _ in ()).throw(ValueError("oob"))).snapshot()
