import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_four_dashboards_cover_sixteen_archived_problems():
    manifest = json.loads((ROOT / "examples/results/problem_panels.json").read_text())
    expected = {
        2: 4613732,
        7: 104743,
        9: 31875000,
        10: 142913828922,
        12: 76576500,
        15: 137846528820,
        16: 1366,
        18: 1074,
        25: 4782,
        28: 669171001,
        31: 73682,
        39: 840,
        48: 9110846700,
        50: 997651,
        76: 190569291,
        81: 427337,
    }
    assert len(manifest) == 4
    actual = {}
    for name, entries in manifest.items():
        assert len(entries) == 4
        image = (ROOT / f"examples/results/problem_panels_{name}.png").read_bytes()
        assert image[:8] == b"\x89PNG\r\n\x1a\n"
        assert image[12:16] == b"IHDR"
        assert struct.unpack(">II", image[16:24]) == (1800, 1200)
        assert image[-8:-4] == b"IEND"
        for entry in entries:
            assert entry["problem"] not in actual
            assert entry["source_files"]
            assert all((ROOT / "solutions" / name).is_file() for name in entry["source_files"])
            actual[entry["problem"]] = entry["answer"]
    assert actual == expected
