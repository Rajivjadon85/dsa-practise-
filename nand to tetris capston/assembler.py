#!/usr/bin/env python3
"""
Hack Assembler for Nand to Tetris Capstone Project
Student: Rajiv Jadon
Roll Number: 2501010174
Personal Number K = 74
K mod 3 = 2 -> Extra Feature: Print a warning if the same label is written twice.
"""

import sys
import os

# Predefined symbols in Hack architecture
PREDEFINED_SYMBOLS = {
    'SP': 0,
    'LCL': 1,
    'ARG': 2,
    'THIS': 3,
    'THAT': 4,
    'R0': 0,
    'R1': 1,
    'R2': 2,
    'R3': 3,
    'R4': 4,
    'R5': 5,
    'R6': 6,
    'R7': 7,
    'R8': 8,
    'R9': 9,
    'R10': 10,
    'R11': 11,
    'R12': 12,
    'R13': 13,
    'R14': 14,
    'R15': 15,
    'SCREEN': 16384,
    'KBD': 24576
}

# Computation bit patterns: comp -> a c1 c2 c3 c4 c5 c6 (7 bits)
COMP_TABLE = {
    # a = 0
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "!D": "0001101",
    "!A": "0110001",
    "-D": "0001111",
    "-A": "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "A+D": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "A&D": "0000000",
    "D|A": "0010101",
    "A|D": "0010101",
    # a = 1
    "M": "1110000",
    "!M": "1110001",
    "-M": "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "M+D": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "M&D": "1000000",
    "D|M": "1010101",
    "M|D": "1010101"
}

# Destination bit patterns: dest -> d1 d2 d3 (3 bits)
DEST_TABLE = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "DM": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111",
    "ADM": "111"
}

# Jump bit patterns: jump -> j1 j2 j3 (3 bits)
JUMP_TABLE = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111"
}


def clean_line(line: str) -> str:
    """Removes inline comments and whitespace."""
    comment_idx = line.find('//')
    if comment_idx != -1:
        line = line[:comment_idx]
    return line.strip()


def assemble(asm_filepath: str, output_filepath: str = None) -> list:
    """
    Translates a Hack assembly (.asm) file into machine code (.hack).
    Includes the K mod 3 == 2 extra feature:
    Warns if a label is defined multiple times.
    """
    with open(asm_filepath, 'r') as f:
        raw_lines = f.readlines()

    # Symbol table initialization
    symbol_table = dict(PREDEFINED_SYMBOLS)
    defined_labels = {}  # Tracks label -> original line number for duplicate check

    # First Pass: Record label positions and check for duplicates (K mod 3 == 2)
    rom_address = 0
    clean_instructions = []

    for line_num, raw_line in enumerate(raw_lines, start=1):
        line = clean_line(raw_line)
        if not line:
            continue

        if line.startswith('(') and line.endswith(')'):
            label = line[1:-1].strip()
            # Extra Feature (K mod 3 == 2): Print warning if same label is written twice
            if label in defined_labels:
                print(f"[WARNING] Line {line_num}: Duplicate label '({label})' detected! (Previously defined at line {defined_labels[label]})")
            else:
                defined_labels[label] = line_num
                symbol_table[label] = rom_address
        else:
            clean_instructions.append((line_num, line))
            rom_address += 1

    # Second Pass: Translate instructions to 16-bit binary
    machine_code = []
    next_variable_address = 16

    for line_num, line in clean_instructions:
        if line.startswith('@'):
            # A-instruction: @value
            value_str = line[1:].strip()
            if value_str.isdigit():
                address = int(value_str)
            else:
                # Variable or symbol
                if value_str not in symbol_table:
                    symbol_table[value_str] = next_variable_address
                    next_variable_address += 1
                address = symbol_table[value_str]

            binary_instruction = format(address, '016b')
            machine_code.append(binary_instruction)
        else:
            # C-instruction: dest=comp;jump
            dest_part = ""
            comp_part = ""
            jump_part = ""

            temp = line
            if ';' in temp:
                temp, jump_part = temp.split(';', 1)
                jump_part = jump_part.strip()

            if '=' in temp:
                dest_part, comp_part = temp.split('=', 1)
                dest_part = dest_part.strip()
                comp_part = comp_part.strip()
            else:
                comp_part = temp.strip()

            if comp_part not in COMP_TABLE:
                raise ValueError(f"Line {line_num}: Invalid comp expression '{comp_part}'")
            if dest_part not in DEST_TABLE:
                raise ValueError(f"Line {line_num}: Invalid dest expression '{dest_part}'")
            if jump_part not in JUMP_TABLE:
                raise ValueError(f"Line {line_num}: Invalid jump expression '{jump_part}'")

            comp_bits = COMP_TABLE[comp_part]
            dest_bits = DEST_TABLE[dest_part]
            jump_bits = JUMP_TABLE[jump_part]

            binary_instruction = "111" + comp_bits + dest_bits + jump_bits
            machine_code.append(binary_instruction)

    # Write output to .hack file if output_filepath is specified
    if output_filepath is None:
        base, _ = os.path.splitext(asm_filepath)
        output_filepath = base + ".hack"

    with open(output_filepath, 'w') as f:
        for code in machine_code:
            f.write(code + '\n')

    print(f"Assembly successful: {asm_filepath} -> {output_filepath} ({len(machine_code)} instructions)")
    return machine_code


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python assembler.py <program.asm> [output.hack]")
        sys.exit(1)

    asm_file = sys.argv[1]
    out_file = sys.argv[2] if len(sys.argv) > 2 else None
    assemble(asm_file, out_file)
