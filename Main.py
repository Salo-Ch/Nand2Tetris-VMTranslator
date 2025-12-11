import sys
from vm_translator import VMTranslator

def main():
    """Reads the file given, passes it to the VMTranslator, and writes it into the output file."""
    if len(sys.argv) < 2:
        print("File not specified")
        return

    with open(sys.argv[1], "r") as f:
        translator = VMTranslator(read_file(f))
        out = translator.translate()
        
        # with open(sys.argv[1].split('.')[0] + ".asm", "w") as f:
        #     f.writelines(out)

def read_file(f):
    for line in f:
        yield line

if __name__ == "__main__":
    main()