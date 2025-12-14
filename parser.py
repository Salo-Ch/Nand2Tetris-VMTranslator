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
            if "//" in line:
                line = line.split("//")[0]
            line = line.strip()
            if len(line) == 0:
                continue

            parts = line.split(" ")
            match parts[0]:
                case "push":
                    self.command_type = CommandType.PUSH
                case "pop":
                    self.command_type = CommandType.POP
                case "add" | "sub" | "neg" | "eq" | "gt" | "lt" | "and" | "or" | "not":
                    self.command_type = CommandType.ARITHMETIC
            
            if self.command_type == CommandType.PUSH or self.command_type == CommandType.POP:
                self.arg1 = parts[1]
                self.arg2 = int(parts[2])
            elif self.command_type == CommandType.ARITHMETIC:
                self.arg1 = parts[0]
            return True
        return False
    
    @staticmethod
    def read_file(file):
        for line in file:
            yield line

class CommandType(Enum):
    ARITHMETIC = 1
    PUSH = 2
    POP = 3