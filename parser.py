from typing import Generator

class Parser:
    def __init__(self, lines: Generator) -> None:
        self.lines: Generator = lines

        self.command = None
        self.segment = None
        self.value = None
    
    def next_line(self):
        """Parses the next line of the .vm file.
        Returns True if the next line was read.
        Return False if the end of the Generator was reached.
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
            self.command = parts[0]
            if self.command == "push" or self.command == "pop":
                self.segment = parts[1]
                self.value = int(parts[2])
            
            return True
        
        return False