import numpy as np
from itertools import groupby

f = open("input")

lines = f.readlines()
lines = [l.strip() for l in lines]

# Source - https://stackoverflow.com/a/3844832
# Posted by kennytm, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-16, License - CC BY-SA 4.0
            
def all_equal(iterable):
    g = groupby(iterable)
    return next(g, True) and not next(g, False)

def check_line(line:np.ndarray) -> bool:
    line = np.delete(line, np.where(line=="?"))
    return all_equal(line)

def count_instructions_pt1(lines:list[str]) -> int:
    total = 0
    
    for line in lines:    
        # print(f"{line=}")
        instructions = len(line) # Max number of instructions
        
        for pattern_len in np.arange(len(line), 0, -1):
            # Pad the line with ? so its length is multiple of pattern_len
            if len(line) % pattern_len:
                padded_line = line + "?" * (pattern_len - len(line) % pattern_len)
            else:
                padded_line = line

            mat = [list(padded_line[i:i+pattern_len]) for i in np.arange(0, len(line), pattern_len)]
            mat = np.array(mat)
            
            # print(mat)
            if all(np.apply_along_axis(check_line, 0, mat)):
                # print(f"{mat[0,]} is good!")
                instructions = pattern_len   
            
            # print(f"{pattern_len=} - {instructions=} {total=}")
                        
        total += instructions
        
    return total
        
            
            
test = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"] # 3 + 2 + 5 + 4 + 1 + 1 = 16 instructions

assert(count_instructions_pt1(test) == 16)

print(count_instructions_pt1(lines))

# PART 2

