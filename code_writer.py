from parser import CommandType

class CodeWriter:
    push_asm = """//push {segment} {index}
@{index}
D=A
@{seglbl}
A=A+D
D=M
@SP
M=D
@SP
M=M+1
"""
    push_constant_asm = """//push constant {i}
@{i}
D=A
@SP
A=M
M=D
@SP
M=M+1
"""
    pop_asm = """//pop {segment} {index}
@{index}
D=A
@{seglbl}
D=M+D
@R13
M=D
@SP
M=M-1
@R13
A=M
M=D
"""

    segment_labels = {
        "local": "LCL",
        "argument": "ARG",
        "this": "THIS",
        "that": "THAT"
    }

    def __init__(self, file_name) -> None:
        self.file = open(file_name, "w")
    
    def write_arithmetic(self, command: str):
        pass

    def write_push_pop(self, command: CommandType, segment: str, index: int):
        if segment == "constant":
            asm = CodeWriter.push_constant_asm.format(i=index)
            self.file.write(asm)
            return        
        elif segment == "temp":
            seg_offset = str(5)
        else:
            seg_offset = CodeWriter.segment_labels[segment]
            
        if command == CommandType.PUSH:
            asm = CodeWriter.push_asm.format(segment=segment, index=index, seglbl=seg_offset)
        else:
            asm = CodeWriter.pop_asm.format(segment=segment, index=index, seglbl=seg_offset)
        self.file.write(asm)
            

    def close(self):
        self.file.close()