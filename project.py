num = int(input("ENTER A NUMBER: "))

if num == 0:
    print("0")
else:
    print("The binary representation is: ", end="")
    
    started = False
    
    for i in range(31, -1, -1):
        bit = (num >> i) & 1
        
        if bit == 1:
            started = True
            
        if started:
            print(bit, end="")
            
    print()  # Newline at the end