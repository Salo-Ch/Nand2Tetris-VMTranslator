from typing import Generator
from enum import Enum

class Parser:
    def __init__(self, file) -> None:
        self.lines: Generator = Parser.read_file(file)

        self.command_type: CommandType
        self.arg1: str
        self.arg2: int
    
    def advance(self):
        """Parses the next line of the .vm file.
        Returns True if the next line was parsed.
        Returns False if the end of the file was reached.
        """
        # This for loop won't read from the start each time
        # It will continue from where it left off last
        for line in self.lines:
            if self.parse_line(line):
                return True
        return False
    
    def parse_line(self, line: str) -> bool:
        """Parses line and saves the arguments in self.
        If the line wasn't a command returns false. Otherwise it returns true."""

        if "//" in line:
            line = line.split("//")[0]
        line = line.strip()
        if len(line) == 0:
            return False
        
        parts = line.split(" ")
        match parts[0]:
            case "push":
                self.command_type = CommandType.PUSH
            case "pop":
                self.command_type = CommandType.POP
            case "add" | "sub" | "neg" | "eq" | "gt" | "lt" | "and" | "or" | "not":
                self.command_type = CommandType.ARITHMETIC

            case "label":
                self.command_type = CommandType.LABEL
            case "goto":
                self.command_type = CommandType.GOTO
            case "if-goto":
                self.command_type = CommandType.IF
            
            case "function":
                self.command_type = CommandType.FUNCTION
            case "return":
                self.command_type = CommandType.RETURN
            case "call":
                self.command_type = CommandType.CALL
        
        match self.command_type:
            case CommandType.PUSH | CommandType.POP \
                | CommandType.FUNCTION | CommandType.CALL:
                self.arg1 = parts[1]
                self.arg2 = int(parts[2])
            case CommandType.ARITHMETIC:
                self.arg1 = parts[0]
            case CommandType.LABEL | CommandType.GOTO | CommandType.IF:
                self.arg1 = parts[1]
        return True
    
    @staticmethod
    def read_file(file):
        """Generator for reading the given file line by line."""
        for line in file:
            yield line

class CommandType(Enum):
    ARITHMETIC = 1
    PUSH = 2
    POP = 3
    LABEL = 4
    GOTO = 5
    IF = 6
    FUNCTION = 7
    RETURN = 8
    CALL = 9