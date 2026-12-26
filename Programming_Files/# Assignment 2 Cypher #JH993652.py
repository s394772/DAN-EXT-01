# Assignment 2 Cypher #JH993652

alpha1low = 'abcdefghijklmn'
alpha2low = 'opqrstuvwxyz'
upperc1 = 'ABCDEFGHIJKLM'
upperc2 = 'NOPQRSTUVWXYZ'
digits = '0123456789'

#shift values set for testing only, will need to change to user input for both variables
shift1 = 4
shift2 = 1

#character set for testing, will need to change to read raw_text.txt for assignment
text_file = "abcdefghijklmnopqrstuvwxyz\nABCDEFGHIJKLMNOPQRSTUVWXYZ\n0123456789\nHello, World! @#$%\t?" #test input
encrypted_text = "" #define the variable for the encrypted text to be stored in

for char in text_file:
    if char in alpha1low:
        counter = len(alpha1low) #get the length of the string to use for modulus
        position = alpha1low.index(char) #find the position of the character in the string
        new_position = position + (shift1 * shift2) #calculate the new position after shifting
        enc_char = alpha1low[new_position % counter] #get the encrypted character
        print("Original character was: " + char + " and the new character is: " + enc_char) #print the original and new character
    elif char in alpha2low:
        counter = len(alpha2low)
        position = alpha2low.index(char)
        new_position = position - (shift1 + shift2) #shift cypher in the opposite direction for the second half of the alphabet
        enc_char = alpha2low[new_position % counter]
        print("Original character was: " + char + " and the new character is: " + enc_char)
    elif char in upperc1:  
        counter = len(upperc1)   
        position = upperc1.index(char)
        new_position = position - shift1 #shift cypher in the opposite direction for the first half of the uppercase alphabet
        enc_char = upperc1[new_position % counter] #get the encrypted character
        print("Original character was " + char + " and the new character is: " + enc_char)  
    elif char in upperc2:
        counter = len(upperc2)
        position = upperc2.index(char)
        new_position = position + (shift2 ** 2) 
        enc_char = upperc2[new_position % counter]
        print("Original character was " + char + " and the new character is: " + enc_char)
    elif char in digits:
        counter = len(digits)
        position = digits.index(char)
        new_position = position + (shift1 - shift2) #shift cypher of digits forward by the difference of the shift values
        enc_char = digits[new_position % counter]
        print("Original character was " + char + " and the new character is: " + enc_char)
    else:
        enc_char = char
        print("Character not encrytped: " + char + " and the new character is: " + enc_char)

    encrypted_text += enc_char #add the encrypted character to the encrypted text variable

#print ("The encrypted text is: " + encrypted_text) #print the final encrypted text

# REVERSE THE CIPHER

decrypted_text = "" #define the variable for the original text to be stored in

for char in encrypted_text:
    if char in alpha1low:
        counter = len(alpha1low) 
        position = alpha1low.index(char) 
        new_position = position - (shift1 * shift2) 
        dec_char = alpha1low[new_position % counter] 
        print("Encrypted character was: " + char + " and the original character is: " + dec_char) 
    elif char in alpha2low:
        counter = len(alpha2low)
        position = alpha2low.index(char)
        new_position = position + (shift1 + shift2) 
        dec_char = alpha2low[new_position % counter]
        print("Encrypted character was: " + char + " and the original character is: " + dec_char)
    elif char in upperc1:  
        counter = len(upperc1)   
        position = upperc1.index(char)
        new_position = position + shift1 
        dec_char = upperc1[new_position % counter] 
        print("Encrypted character was " + char + " and the original character is: " + dec_char)  
    elif char in upperc2:
        counter = len(upperc2)
        position = upperc2.index(char)
        new_position = position - (shift2 ** 2) 
        dec_char = upperc2[new_position % counter]
        print("Encrypted character was " + char + " and the original character is: " + dec_char)
    elif char in digits:
        counter = len(digits)
        position = digits.index(char)
        new_position = position - (shift1 - shift2) 
        dec_char = digits[new_position % counter]
        print("Encrypted character was " + char + " and the original character is: " + dec_char)
    else:
        dec_char = char
        print("Character not encrytped: " + char + " and the new character is: " + dec_char)

    decrypted_text = decrypted_text + dec_char #add the original character to the original text variable

#print ("The decrypted text is: " + decrypted_text) #print the final original text

if text_file == decrypted_text:
    print("The original text and the decrypted text are the same.")
else:
    print("The decryption failed.")