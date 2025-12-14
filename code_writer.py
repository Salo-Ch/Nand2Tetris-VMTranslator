from parser import CommandType

class CodeWriter:
    push_asm = """//push {comment}
@{index}
D=A
@{seglbl}
A=D+M
D=M
@SP
A=M
M=D
@SP
M=M+1
"""
    push_fixed_asm = """//push {comment}
@{index}{seglbl}
D=A
@SP
A=M
M=D
@SP
M=M+1
"""
    pop_asm = """//pop {comment}
@{index}
D=A
@{seglbl}
D=D+M
@R13
M=D
@SP
AM=M-1
D=M
@R13
A=M
M=D
"""
    pop_fixed_asm = """//pop {comment}
@SP
M=M-1
A=M
D=M
@{index}{seglbl}
M=D
"""

    segment_labels = {
        "local": "LCL",
        "argument": "ARG",
        "this": "THIS",
        "that": "THAT"
    }

    def __init__(self, file_name: str) -> None:
        self.file = open(file_name  + ".asm", "w")

        if "\\" in file_name:
            file_name = file_name.split("\\")[-1]
        if "/" in file_name:
            file_name = file_name.split("/")[-1]
        self.file_name = file_name
    
    def write_arithmetic(self, command: str):
        pass

    def write_push_pop(self, command: CommandType, segment: str, index: int):
        comment = f"{segment} {index}"
        index_str = str(index)
        seg_offset = ""

        match segment:
            case "constant" | "temp" | "static" | "pointer":
                pushasm = CodeWriter.push_fixed_asm
                popasm = CodeWriter.pop_fixed_asm
            case _:
                pushasm = CodeWriter.push_asm
                popasm = CodeWriter.pop_asm
                seg_offset = CodeWriter.segment_labels[segment]

        if segment == "temp":
            index_str = str(index + 5)
        elif segment == "static":
            index_str = f"{self.file_name}.{index}"
        elif segment == "pointer":
            if index == 0:
                index_str = "THIS"
            else:
                index_str = "THAT"
            
        if command == CommandType.PUSH:
            asm = pushasm.format(comment=comment, index=index_str, seglbl=seg_offset)
        else:
            asm = popasm.format(comment=comment, index=index_str, seglbl=seg_offset)

        self.file.write(asm)
            
    def close(self):
        self.file.close()