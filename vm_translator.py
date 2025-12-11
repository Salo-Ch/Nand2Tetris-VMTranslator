from parser import Parser

class VMTranslator:
    def __init__(self, file_lines) -> None:
        self.lines = file_lines
    
    def translate(self):
        parser = Parser(self.lines)
        while parser.next_line():
            print(parser.command, parser.segment, parser.value)