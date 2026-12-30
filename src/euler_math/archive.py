"""Read the verified compressed prime blocks without extracting them."""

import json
from array import array
from pathlib import Path
from zipfile import ZipFile


class PrimeArchive:
    """Index and lazily read the original prime archive blocks."""

    def __init__(self, directory):
        self.directory = Path(directory)
        self.blocks = json.loads((self.directory / "index.json").read_text())

    def read_block(self, index: int) -> array:
        """Read a zero-based block as compact unsigned integers."""
        block = self.blocks[index]
        with ZipFile(self.directory / block["file"]) as archive:
            with archive.open(block["member"]) as file:
                next(file)  # Original source attribution header.
                values = array("I", (int(token) for line in file for token in line.split()))
        if (
            len(values) != block["count"]
            or values[0] != block["first"]
            or values[-1] != block["last"]
        ):
            raise ValueError("Prime archive does not match its index")
        return values

    def through(self, maximum: int):
        """Yield archived prime values <= maximum, loading at most one block at a time."""
        if maximum > self.blocks[-1]["last"]:
            raise ValueError("Requested limit exceeds the available prime archive")
        for i, block in enumerate(self.blocks):
            if block["first"] > maximum:
                break
            for value in self.read_block(i):
                if value > maximum:
                    return
                yield value
