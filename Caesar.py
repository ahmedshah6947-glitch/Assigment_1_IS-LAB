def caesar_encrypt(text, shift):
    # Ensure shift stays within alphabet range
    shift = shift % 26
    
    result = ""  # This will store the encrypted text
    
    # Define lowercase and uppercase alphabets
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Rotate letters
    shifted_lower = lower[shift:] + lower[:shift]
    shifted_upper = upper[shift:] + upper[:shift]

    for ch in text:
        if ch in lower:
            result += shifted_lower[lower.index(ch)]
        
        elif ch in upper:
            result += shifted_upper[upper.index(ch)]
        
        # If character is space, number, or special symbol
        else:
            # Keep it unchanged
            result += ch

    return result

def caesar_decrypt(text, shift):
    shift = shift % 26
    
    result = ""  # This will store the decrypted text
    
    # Define lowercase and uppercase alphabets
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Create shifted alphabets
    shifted_lower = lower[shift:] + lower[:shift]
    shifted_upper = upper[shift:] + upper[:shift]

    for ch in text:
        if ch in shifted_lower:
            result += lower[shifted_lower.index(ch)]
        
        elif ch in shifted_upper:
            result += upper[shifted_upper.index(ch)]
        
        # Keep other characters unchanged
        else:
            result += ch

    return result

# Plain text message
message = "My name is Ahmed"

# Shift value
shift = 4

# Encrypt the message
encrypted = caesar_encrypt(message, shift)
print("Encrypted Text:")
print(encrypted)

# Decrypt the message
decrypted = caesar_decrypt(encrypted, shift)
print("\nDecrypted Text:")
print(decrypted)