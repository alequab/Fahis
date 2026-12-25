"""The addresses a car's computers are asked at and answer from, on 11-bit and on 29-bit CAN (ISO 15765-4).

A short address is asked at 7E0 and answers from 7E8, eight higher. A long one is asked at 18DA10F1 and answers from
18DAF110, with the two ends swapped: 10 is the computer and F1 is the tester.
"""
import re

SHORT_LINE = re.compile(r"([0-9A-F]{3})((?: [0-9A-F]{2})+)")
LONG_LINE = re.compile(r"(18 DA F1 [0-9A-F]{2})((?: [0-9A-F]{2})+)")
ASK_EVERYONE, ASK_EVERYONE_LONG = "7DF", "DB33F1"
ENGINE, ENGINE_LONG = "7E8", "18DAF110"
TESTER = 0xF1


def read_line(line):
    """Split one line from the adapter into (reply address, data bytes), or None if it isn't a CAN frame."""
    found = SHORT_LINE.fullmatch(line) or LONG_LINE.fullmatch(line)
    return (found.group(1).replace(" ", ""), bytes.fromhex(found.group(2))) if found else None


def is_long(address):
    return len(address) == 8


def request_address(reply):
    """Where to ask the computer that answers from this address."""
    return f"18DA{reply[6:]}{reply[4:6]}" if is_long(reply) else f"{int(reply, 16) - 8:03X}"


def reply_address(request):
    """Where a computer asked at this address answers from."""
    return f"18DA{request[6:]}{request[4:6]}" if is_long(request) else f"{int(request, 16) + 8:03X}"


def is_standard(reply):
    """Whether this address belongs to a computer that takes part in standard OBD, such as the engine's."""
    return is_long(reply) or re.fullmatch(r"7E[89A-F]", reply) is not None


def every_request_address(long):
    """Every address a computer might be asked at, for finding which ones are there."""
    if long:
        return [f"18DA{number:02X}{TESTER:02X}" for number in range(0xFF) if number != TESTER]
    return [f"{number:03X}" for number in range(0x700, 0x7E8) if number & 0x0F <= 7]


def header_command(address):
    """The adapter command that sets where requests go. It adds the leading 18 of a long address by itself."""
    return f"ATSH{address[-6:]}"
