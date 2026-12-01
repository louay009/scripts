from randcrack import RandCrack
from pwn import *

# Connect to the game
if args.REMOTE:
    io = remote('1xbet.ctf.ingeniums.club', 1337, ssl = True)  # Replace with the actual host and port
else:
    io = process('./chall.py')  # Replace with the actual challenge script

# Function to extract numbers from the game
def extract_numbers(io):
    numbers = []
    for _ in range(624):  # We need 624 numbers for randcrack
        io.sendlineafter(b"Enter up to 6 comma-separated indices to preview (e.g., 0,10,100):", b"0")
        line = io.recvline().strip()
        if b"Index 0:" in line:
            number = int(line.split(b": ")[1])
            numbers.append(number)
    return numbers

# Function to predict the next 1000 numbers
def predict_numbers(numbers):
    rc = RandCrack()
    for number in numbers:
        rc.submit(number)
    predicted_numbers = [rc.predict_getrandbits(32) for _ in range(1000)]
    return predicted_numbers

# Main exploit
def exploit():
    # Step 1: Extract 624 numbers
    print("Extracting numbers...")
    numbers = extract_numbers(io)
    print(f"Extracted {len(numbers)} numbers.")

    # Step 2: Predict the next 1000 numbers
    print("Predicting numbers...")
    predicted_numbers = predict_numbers(numbers)
    print(f"Predicted {len(predicted_numbers)} numbers.")

    # Step 3: Use the predicted numbers to win the game
    print("Playing the game...")
    for i, number in enumerate(predicted_numbers):
        io.sendlineafter(b"Guess the number:", str(number).encode())
        response = io.recvline().strip()
        if b"Correct!" not in response:
            print(f"Failed at round {i + 1}.")
            break
    else:
        print("Game won! Retrieving flag...")
        io.recvuntil(b"here is your flag : ")
        flag = io.recvline().strip().decode()
        print(f"Flag: {flag}")

    io.close()

# Run the exploit
if __name__ == "__main__":
    exploit()