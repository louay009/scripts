from randcrack import RandCrack

# The numbers you extracted
extracted_numbers = [1928608346, 1874808311, 577354908, 4263619084, 1873668196, 4273672757]

# Initialize RandCrack
rc = RandCrack()

# Feed the extracted numbers to RandCrack
for number in extracted_numbers:
    rc.submit(number)

# Predict the next numbers (up to 1000 rounds)
predicted_numbers = [rc.predict_getrandbits(32) for _ in range(1000)]

# Print the predicted numbers (for debugging)
print("Predicted numbers:")
print(predicted_numbers)

# Now, use these predicted numbers to play the game and retrieve the flag