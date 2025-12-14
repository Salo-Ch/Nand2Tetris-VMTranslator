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
    push_constant_asm = """//push {comment}
@{index}{seglbl}
D=A
@SP
A=M
M=D
@SP
M=M+1
"""
    push_fixed_asm = """//push {comment}
@{index}{seglbl}
D=M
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
AM=M-1
D=M
@{index}{seglbl}
M=D
"""

    pop2push1_asm = """//{command}
@SP
AM=M-1
D=M
A=A-1
"""
    pop1push1_asm = """//{command}
@SP
A=M-1
"""

    pop2push1jump_asm = pop2push1_asm + """M=M-D
@{label}_TRUE
M;{jump}
M=0
@{label}_END
0;JMP
({label}_TRUE)
M=-1
({label}_END)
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

        self.eq_count = 0
        self.gt_count = 0
        self.lt_count = 0
    
    def write_arithmetic(self, command: str):
        match command:
            case "neg" | "not":
                asm = CodeWriter.pop1push1_asm
            case _:
                asm = CodeWriter.pop2push1_asm
        
        match command:
            case "add":
                asm += "M=D+M"
            case "sub":
                asm += "M=M-D"
            case "neg":
                asm += "M=-M"
            case "eq":
                asm = CodeWriter.pop2push1jump_asm.format(jump="JEQ", label=f"{self.file_name}.EQ.{self.eq_count}")
                self.eq_count+=1
            case "gt":
                asm = CodeWriter.pop2push1jump_asm.format(jump="JGT", label=f"{self.file_name}.GT.{self.gt_count}")
                self.gt_count+=1
            case "lt":
                asm = CodeWriter.pop2push1jump_asm.format(jump="JLT", label=f"{self.file_name}.LT.{self.lt_count}")
                self.lt_count+=1
            case "and":
                asm += "M=D&M"
            case "or":
                asm += "M=D|M"
            case "not":
                asm += "M=!M"
        asm += "\n"
        asm = asm.format(command=command)

        self.file.write(asm)

    def write_push_pop(self, command: CommandType, segment: str, index: int):
        comment = f"{segment} {index}"
        index_str = str(index)
        seg_offset = ""

        match segment:
            case "constant":
                pushasm = CodeWriter.push_constant_asm
                popasm = ""
            case "temp" | "static" | "pointer":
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