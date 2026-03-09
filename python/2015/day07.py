from __future__ import annotations
import re
import numpy as np
import time

operation_mapping : dict = {
        'LSHIFT': lambda x, y: int(np.uint16(x) << np.uint16(y)),
        'RSHIFT': lambda x, y: int(np.uint16(x) >> np.uint16(y)),
        'OR': lambda x, y: int(np.uint16(x) | np.uint16(y)),
        'AND': lambda x, y: int(np.uint16(x) & np.uint16(y)),
        'NOT': lambda x, y: int(~np.uint16(y)),
        '': lambda x, y: int(np.uint16(y)),
    }

class Wire():
    def __init__(self, name : str, lhw : Wire | int = None, operator : str = '', rhw : Wire | int = None):
        self._lhw : Wire | int = lhw 
        self._rhw : Wire | int = rhw 
        self._operator : str = operator 
        self._name : str = name
        self._targets : set[Wire] = set()

    def set_wire(self, lhw : Wire | int = None, operator : str = '', rhw : Wire | int = None):
        self._lhw : Wire | int = lhw 
        self._rhw : Wire | int = rhw 
        self._operator : str = operator 

    def calculate_and_set_signal(self) -> int:
        rhw : int = self._rhw if isinstance(self._rhw, int) else self._rhw.calculate_and_set_signal()
        lhw : int = self._lhw if isinstance(self._lhw, int) or self._lhw == None else self._lhw.calculate_and_set_signal()

        self._rhw = operation_mapping[self._operator](lhw, rhw)
        self._lhw = None 
        self._operator = ''
        return self._rhw

    def add_target(self, target):
        self._targets.add(target)


def generate_wires() -> dict[str, Wire]:
    wires: dict[str, Wire] = {}
    with open('2015/day07.txt') as inputFile:
        for line in inputFile.readlines():
            operation : list[str] = re.findall(r'LSHIFT|RSHIFT|NOT|AND|OR', line)
            operands : list[str] = re.findall(r'[a-z]+|[0-9]+', line)

            # first, go through and add all the wires if they don't exist yet
            for wire_name in operands:
                if wire_name not in wires and not wire_name.isnumeric():
                    wires[wire_name] = Wire(name=wire_name)
            
            # set operation or NOT
            if len(operands) == 2:
                rhw = wires[operands[0]] if not operands[0].isnumeric() else int(operands[0])
                operator = '' if len(operation) == 0 else operation[0]
                wires[operands[1]].set_wire(rhw=rhw, operator=operator) 
                if isinstance(rhw, Wire):
                    rhw.add_target(wires[operands[1]])

            # dyatic functions
            elif len(operands) == 3:
                lhw = wires[operands[0]] if not operands[0].isnumeric() else int(operands[0])
                rhw = wires[operands[1]] if not operands[1].isnumeric() else int(operands[1])
                wires[operands[2]].set_wire(lhw=lhw, rhw=rhw, operator=operation[0])
                if isinstance(rhw, Wire):
                    rhw.add_target(wires[operands[2]])
                if isinstance(lhw, Wire):
                    lhw.add_target(wires[operands[2]])

    return wires

def calculate_wiring(wires) -> int:
    # find all "root" wires, i.e. wires that have already been set
    roots : set[Wire] = {wires[wire] for wire in wires if wires[wire]._operator == '' and isinstance(wires[wire]._rhw, int)}
    targets : set[Wire] = {item for targets in [wire._targets for wire in roots] for item in targets}

    while wires['a'] not in roots:
        # go through each target and calculate it 
        # it is only calculatable if both it's lhw and rhw are in the roots, an int, or None
        new_targets : set[Wire] = set()
        calculated : set[Wire] = set()
        for target in targets:
            if (target._lhw in roots or isinstance(target._lhw, int) or target._lhw == None) and (target._rhw in roots or isinstance(target._rhw, int) or target._rhw == None):
                # Calculate the wire's signal
                target.calculate_and_set_signal()
                # add the newly calculated wire's targets to the new_targets for updating later
                new_targets.update(target._targets)
                calculated.add(target)

        # update target by removing the ones that just got calculated
        # update root by adding the ones that just got calculated
        for item in calculated:
            roots.add(item)
            targets.remove(item)

        # update the targets
        targets.update(new_targets)

    return wires['a'].calculate_and_set_signal()

wires = generate_wires()
solution = calculate_wiring(wires)
print(solution)

# reset the wires, redo the calculation but with b's signal rewritten by the previous solution
wires = generate_wires()
wires['b'].set_wire(rhw=solution)
solution = calculate_wiring(wires)
print(solution)

