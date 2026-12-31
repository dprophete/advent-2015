#!/usr/bin/env python


from dataclasses import dataclass

from utils import pp_day, time_it


@dataclass
class IntOrReg:
    value: int | str

    def val(self, machine: dict[str, int]) -> int:
        if isinstance(self.value, int):
            return self.value
        else:
            return machine[self.value]

    def ready(self, machine: dict[str, int]) -> bool:
        if isinstance(self.value, int):
            return True
        else:
            return self.value in machine


@dataclass
class OpAssign:
    src: IntOrReg
    dst: str
    done: bool = False

    def ready(self, machine: dict[str, int]) -> bool:
        return self.src.ready(machine)

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = self.src.val(machine)
        self.done = True


@dataclass
class OpAnd:
    r1: IntOrReg
    r2: IntOrReg
    dst: str
    done: bool = False

    def ready(self, machine: dict[str, int]) -> bool:
        return self.r1.ready(machine) and self.r2.ready(machine)

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = self.r1.val(machine) & self.r2.val(machine)
        self.done = True


@dataclass
class OpOr:
    r1: IntOrReg
    r2: IntOrReg
    dst: str
    done: bool = False

    def ready(self, machine: dict[str, int]) -> bool:
        return self.r1.ready(machine) and self.r2.ready(machine)

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = self.r1.val(machine) | self.r2.val(machine)
        self.done = True


@dataclass
class OpNot:
    src: IntOrReg
    dst: str
    done: bool = False

    def ready(self, machine: dict[str, int]) -> bool:
        return self.src.ready(machine)

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = ~self.src.val(machine) & 0xFFFF
        self.done = True


@dataclass
class OpLShift:
    src: IntOrReg
    idx: IntOrReg
    dst: str
    done: bool = False

    def ready(self, machine: dict[str, int]) -> bool:
        return self.src.ready(machine) and self.idx.ready(machine)

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = (self.src.val(machine) << self.idx.val(machine)) & 0xFFFF
        self.done = True


@dataclass
class OpRShift:
    src: IntOrReg
    idx: IntOrReg
    dst: str
    done: bool = False

    def ready(self, machine: dict[str, int]) -> bool:
        return self.src.ready(machine) and self.idx.ready(machine)

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = (self.src.val(machine) >> self.idx.val(machine)) & 0xFFFF
        self.done = True


type Operation = OpAssign | OpAnd | OpOr | OpNot | OpLShift | OpRShift

# --------------------------------------------------------------------------------
# p1
# --------------------------------------------------------------------------------


def parse_int_or_reg(s: str) -> IntOrReg:
    try:
        return IntOrReg(int(s))
    except ValueError:
        return IntOrReg(s)


def parse_line(line: str) -> Operation:
    parts = line.split(" ")
    if parts[1] == "->":
        return OpAssign(src=parse_int_or_reg(parts[0]), dst=parts[2])
    elif parts[1] == "AND":
        return OpAnd(
            r1=parse_int_or_reg(parts[0]), r2=parse_int_or_reg(parts[2]), dst=parts[4]
        )
    elif parts[1] == "OR":
        return OpOr(
            r1=parse_int_or_reg(parts[0]), r2=parse_int_or_reg(parts[2]), dst=parts[4]
        )
    elif parts[1] == "RSHIFT":
        return OpRShift(
            src=parse_int_or_reg(parts[0]), idx=parse_int_or_reg(parts[2]), dst=parts[4]
        )
    elif parts[1] == "LSHIFT":
        return OpLShift(
            src=parse_int_or_reg(parts[0]), idx=parse_int_or_reg(parts[2]), dst=parts[4]
        )
    elif parts[0] == "NOT":
        return OpNot(src=parse_int_or_reg(parts[1]), dst=parts[3])
    else:
        raise ValueError(f"Unknown instruction: {line}")


def parse_content(content: str) -> list[Operation]:
    return [parse_line(line) for line in content.splitlines()]


def p1(content: str) -> int:
    ops = parse_content(content)
    machine: dict[str, int] = {}

    did_execute_one = True

    while did_execute_one:
        did_execute_one = False
        for op in ops:
            if not op.done and op.ready(machine):
                op.run(machine)
                did_execute_one = True

    for k in sorted(machine.keys()):
        print(f"{k}: {machine[k]}")

    return machine["a"]


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 7: Some Assembly Required")
assert time_it(p1, "p1", "data/07_input.txt") == 569999
# assert time_it(p2, "p2", "data/07_input.txt") == 17836115
