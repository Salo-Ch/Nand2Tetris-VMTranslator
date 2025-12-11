from parser import Parser

class VMTranslator:
    def __init__(self, file_lines) -> None:
        self.lines = file_lines
    
    def translate(self):
        parser = Parser(self.lines)
        while parser.advance():
            print(parser.command_type, parser.arg1, parser.arg2)