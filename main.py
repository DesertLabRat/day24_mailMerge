#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("Input/Names/invited_names.txt", "r") as file:
    contents = file.readlines()
    for item in contents:
        clean = item.strip()
        # print(clean)

        with open("Input/Letters/starting_letter.txt") as archivo:
            contento = archivo.readlines()
            contento[0] = contento[0].replace("[name]", clean)
            # print(contento[0])
            f = open(f"Output/ReadyToSend/{clean}.txt", "w")
            f.writelines(contento)
            f.close()
            archivo.close()

    file.close()
