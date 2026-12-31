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


@dataclass
class OpAssign:
    src: IntOrReg
    dst: str

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = self.src.val(machine)


@dataclass
class OpAnd:
    r1: IntOrReg
    r2: IntOrReg
    dst: str
    done: bool = False

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = self.r1.val(machine) & self.r2.val(machine)


@dataclass
class OpOr:
    r1: IntOrReg
    r2: IntOrReg
    dst: str
    done: bool = False

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = self.r1.val(machine) | self.r2.val(machine)


@dataclass
class OpNot:
    src: IntOrReg
    dst: str
    done: bool = False

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = ~self.src.val(machine) & 0xFFFF


@dataclass
class OpLShift:
    src: IntOrReg
    idx: IntOrReg
    dst: str

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = (self.src.val(machine) << self.idx.val(machine)) & 0xFFFF


@dataclass
class OpRShift:
    src: IntOrReg
    idx: IntOrReg
    dst: str

    def run(self, machine: dict[str, int]) -> None:
        machine[self.dst] = (self.src.val(machine) >> self.idx.val(machine)) & 0xFFFF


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
    all_deps: dict[str, Operation] = {op.dst: op for op in ops}

    machine = resolve_reg(IntOrReg("a"), all_deps)
    return machine["a"]


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


def resolve_reg(r: IntOrReg, all_deps: dict[str, Operation]) -> dict[str, int]:
    machine: dict[str, int] = {}

    def inner(r: IntOrReg):
        # we have a value already
        if isinstance(r.value, int):
            return

        # we have a reg name
        reg_name = r.value

        # value is already computed
        if reg_name in machine:
            return

        op: Operation = all_deps[reg_name]

        if isinstance(op, OpAssign):
            inner(op.src)
        elif isinstance(op, OpAnd):
            inner(op.r1)
            inner(op.r2)
        elif isinstance(op, OpOr):
            inner(op.r1)
            inner(op.r2)
        elif isinstance(op, OpNot):
            inner(op.src)
        elif isinstance(op, OpLShift):
            inner(op.src)
            inner(op.idx)
        else:  # elif isinstance(op, OpRShift):
            inner(op.src)
            inner(op.idx)
        op.run(machine)

    inner(r)
    return machine


def p2(content: str) -> int:
    ops = parse_content(content)
    all_deps: dict[str, Operation] = {op.dst: op for op in ops}
    all_deps["b"] = OpAssign(src=IntOrReg(46065), dst="b")

    machine = resolve_reg(IntOrReg("a"), all_deps)
    return machine["a"]


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 7: Some Assembly Required")
assert time_it(p1, "p1", "data/07_input.txt") == 46065
assert time_it(p2, "p2", "data/07_input.txt") == 14134
