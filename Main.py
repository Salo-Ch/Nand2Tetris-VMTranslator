import sys
from pathlib import Path

from parser import Parser, CommandType
from code_writer import CodeWriter

def main():
    if len(sys.argv) < 2:
        print("Path not specified")
        return

    path = Path(sys.argv[1])
    if path.is_file():
        with path.open("r") as input_file:
            file_name = path.stem
            with path.with_suffix(".asm").open("w") as output_file:
                translate_file(input_file, output_file, file_name)
    elif path.is_dir():
        files = (p for p in Path(sys.argv[1]).iterdir() if p.is_file() and p.suffix == ".vm")
        with (path / f"{path.name}.asm").open("w") as output_file:
            for file_path in files:
                file_name = file_path.stem
                with file_path.open("r") as input_file:
                    translate_file(input_file, output_file, file_name)
    else:
        print("Invalid path.")

def translate_file(input_file, output_file, file_name: str):
    """Given open input and output files, translates the vm code
    from the input file into asm code in the output file."""
    parser = Parser(input_file)
    code_writer = CodeWriter(output_file, file_name)
    while parser.advance():
        if parser.command_type == CommandType.ARITHMETIC:
            code_writer.write_arithmetic(parser.arg1)
        if parser.command_type == CommandType.PUSH or parser.command_type == CommandType.POP:
            code_writer.write_push_pop(parser.command_type, parser.arg1, parser.arg2)

if __name__ == "__main__":
    main()