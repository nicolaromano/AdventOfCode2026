def get_pos(input:str, debug:bool=False) -> int:
    pattern = "oygbvr"
    current_pattern = pattern
    current_pos = 0

    if debug:
        print(pattern*5)
        print(" "*(current_pos-1)+"^")

    for i in input:
        pos_in_pattern = current_pattern.find(i) + 1
        
        current_pattern = current_pattern[pos_in_pattern:] + current_pattern[0:pos_in_pattern]
        
        current_pos += pos_in_pattern        
        if debug:
            print(f"{current_pattern=} - Instruction: {i} - {current_pos=}")
            print(pattern*5)
            print(" "*(current_pos-1)+"^")
    
    return current_pos

#### TEST CASES ####

test1 = "obbvb" # result = 16
test2 = "roygbv" # result = 11
test3 = "vbgyor" # result = 30
test4 = "vvvvvv" # result = 35

assert(get_pos(test1) == 16)
print("Test 1 OK\n")
assert(get_pos(test2) == 11)
print("Test 2 OK\n")
assert(get_pos(test3) == 30)
print("Test 3 OK\n")
assert(get_pos(test4) == 35)
print("Test 4 OK\n")

# PART 1
f = open("input")
input = f.readline()

print(get_pos(input))