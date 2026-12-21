successful = True
for number in range(3): # range accounting number
    print("Attempt")
    if successful:
        print("Successful")
        break

else:
    print("Attempted 3 times and failed")


for x in reversed(range(5,50,5)):  # reversed(decreasing account)
    print(x)
print("Happy new year!")

print('-------------------------------------------')

for x in range(1,21):
    if x == 13:
        continue # to skip the number 13
    else:
        print(x)

for n in range(1,5):
    if n == 2:
        break
    else:
        print(n)