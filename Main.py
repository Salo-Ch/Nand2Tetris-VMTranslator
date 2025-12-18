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
                code_writer = CodeWriter(output_file, "BOOTSTRAP")
                code_writer.write_bootstrapper()
                code_writer.set_file_name(file_name)
                translate_file(input_file, code_writer)
    elif path.is_dir():
        files = (p for p in Path(sys.argv[1]).iterdir() if p.is_file() and p.suffix == ".vm")
        with (path / f"{path.name}.asm").open("w") as output_file:
            code_writer = CodeWriter(output_file, "BOOTSTRAP")
            code_writer.write_bootstrapper()
            for file_path in files:
                file_name = file_path.stem
                code_writer.set_file_name(file_name)
                with file_path.open("r") as input_file:
                    translate_file(input_file, code_writer)
    else:
        print("Invalid path.")

def translate_file(input_file, code_writer):
    """Given open input and output files, translates the vm code
    from the input file into asm code in the output file."""
    parser = Parser(input_file)
    while parser.advance():
        match parser.command_type:
            case CommandType.ARITHMETIC:
                code_writer.write_arithmetic(parser.arg1)
            case CommandType.PUSH | CommandType.POP:
                code_writer.write_push_pop(parser.command_type, parser.arg1, parser.arg2)

            case CommandType.LABEL:
                code_writer.write_label(parser.arg1)
            case CommandType.GOTO:
                code_writer.write_goto(parser.arg1)
            case CommandType.IF:
                code_writer.write_if(parser.arg1)
            
            case CommandType.FUNCTION:
                code_writer.write_function(parser.arg1, parser.arg2)
            case CommandType.RETURN:
                code_writer.write_return()
            case CommandType.CALL:
                code_writer.write_call(parser.arg1, parser.arg2)

if __name__ == "__main__":
    main()