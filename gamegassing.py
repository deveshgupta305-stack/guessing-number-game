import random
random.randint(1,100)
jackpot = random.randint(1,100)
guess = int(input(" gessing start "))
count = 1
while guess != jackpot:
    if guess < jackpot:
        print(" gess higher ")
    else:
        print("gess lower")  

    guess = int(input ("again try "))      
    count+=1

print("sahi jawab")    
print("you took ", count ," attempts")