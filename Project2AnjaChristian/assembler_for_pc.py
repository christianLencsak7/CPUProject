# Christian Lencsak and Anja Lubbe
# I pledge my honor that I have abided by the Stevens Honor System 

#opcode values for each instruction 
OPCODE = {
    "ADD": "00", 
    "SUB": "01",  
    "LDR": "10", 
    "STR": "11"   
}

#variables to track what section im in
in_text = False
in_data = False

#lists to store the parsed data 
instructions = []
data_values = []

#function to parse the instruction line into individual components
def parse_instruction(line):
    return line.replace(",", "").split()

#opens the text file and loops through each line
with open("assembly_code.txt", "r") as file:
    for line in file:
        line = line.split("//")[0].strip() #this removes comments and whitespaces 
        #if statement to skip empty lines in txt file
        if line:  
            parts = parse_instruction(line)
            if ".text" in parts:
                in_text = True
                in_data = False
                print("Found text")
            elif ".data" in parts:
                in_text = False
                in_data = True
                print("Found data")
            else:
                print(parts)
            if in_text:
                instructions.append(parts)
            if in_data: 
                data_values.append(parts)

#this function converts the line instructions into binary 
def encode_instructions():
    encoded = []
    for instruction in instructions:
        if instruction[0] not in OPCODE:
            continue
        opcode = instruction[0]
        opcode_binary = OPCODE.get(opcode, "00")
        if opcode_binary == "00" or "01":  
            rd = instruction[1]      
            rn = instruction[2] 
            rm = instruction[3]
            if rm[0] == 'X':
                rm_num = int(rm[1])
            else:
                rm_num = int(rm)
        else:
            rd = instruction[3]
            rn = instruction[2]
            rm = instruction[1]
        rm_binary = format(rm_num, '02b')
        rd_num = int(rd[1])  
        rn_num = int(rn[1])
        rd_binary = format(rd_num, '02b')
        rn_binary = format(rn_num, '02b')
         
        binary_string = f"{opcode_binary}{rn_binary}{rm_binary}{rd_binary}"
        instruction_value = int(binary_string, 2) 
        hex_value = hex(instruction_value)[2:]     
        encoded.append(hex_value)
      
        print(f"{instruction} -> {binary_string}")
    return encoded

encoded_instructions = encode_instructions()
print(encoded_instructions)

with open("instruction.txt","w") as f:
    i = 0
    f.write("v3.0 hex words addressed\n")
    for code in encoded_instructions:
        if i % 4 == 0:
            if i != 0:
                f.write("\n") 
            f.write("0"+str(i)+": ")
        i += 1
        f.write(code+" ")

def encode_data():
    encoded_d = []
    for data in data_values:
        if data[0] == ".data":
            continue
        value = int(data[1])
        hex_val = hex(value)[2:]
        encoded_d.append(hex_val)
    return encoded_d

encoded_data = encode_data()
 
with open("data_cpu.txt","w") as f:
    i = 0
    f.write("v3.0 hex words addressed\n")
    for code in encoded_data:
        if i % 4 == 0: 
            f.write("0"+str(i)+": ")
        i += 1
        f.write(code + " ")
