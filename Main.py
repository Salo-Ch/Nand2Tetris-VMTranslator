import sys

from parser import Parser, CommandType
from code_writer import CodeWriter

def main():
    if len(sys.argv) < 2:
        print("File not specified")
        return

    with open(sys.argv[1], "r") as f:
        parser = Parser(read_file(f))
        if sys.argv[1].startswith("."):
            path = "." + sys.argv[1].split('.')[1]
        else:
            path = sys.argv[1].split('.')[0]
        code_writer = CodeWriter(path)
        
        while parser.advance():
            if parser.command_type == CommandType.ARITHMETIC:
                code_writer.write_arithmetic(parser.arg1)
            if parser.command_type == CommandType.PUSH or parser.command_type == CommandType.POP:
                code_writer.write_push_pop(parser.command_type, parser.arg1, parser.arg2)

def read_file(f):
    for line in f:
        yield line

if __name__ == "__main__":
    main()