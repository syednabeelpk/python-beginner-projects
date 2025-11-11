#Make a program that tells the number of vowels and consonants in a sentence inputted by the user.
sen=input("Enter a sentence: ")
vc=0
cc=0
for i in sen:
    if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
        vc=vc+1
    else:
        cc=cc+1
print(f"\nThe number of vowels in \"{sen}\" is",vc)
print(f"The number of consonant in \"{sen}\" is",cc)        