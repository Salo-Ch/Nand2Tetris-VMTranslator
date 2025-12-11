from parser import CommandType

class CodeWriter:
    push_asm = """//push {comment}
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
    push_constant_asm = """//push {comment}
@{i}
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
        self.file_name = file_name
        self.file = open(file_name + ".asm", "w")
    
    def write_arithmetic(self, command: str):
        pass

    def write_push_pop(self, command: CommandType, segment: str, index: int):
        match segment:
            case "constant":
                asm = CodeWriter.push_constant_asm.format(comment=f"constant {index}")
                self.file.write(asm)
                return
            # case "static":
            #     comment = f"static {index} -- from file {self.file_name}"
            case "temp":
                seg_offset = str(5)
                comment = f"temp {index}"
            case "pointer":
                comment = f"pointer {index}"
                if index == 0:
                    seg_offset = CodeWriter.segment_labels["this"]
                else:
                    seg_offset = CodeWriter.segment_labels["that"]
                index = 0
                
            case _:
                seg_offset = CodeWriter.segment_labels[segment]
                comment = f"{segment} {index}"

        if command == CommandType.PUSH:
            asm = CodeWriter.push_asm.format(comment=comment, index=index, seglbl=seg_offset)
        else:
            asm = CodeWriter.pop_asm.format(comment=comment, index=index, seglbl=seg_offset)
        self.file.write(asm)
            

    def close(self):
        self.file.close()