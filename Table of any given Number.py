#Make a program that prints the multiplication table of a number inputted by the user.
no=int(input("Enter a number to print the table of: "))
for i in range(1,11):
    table=no*i
    print(f"{no}x{i}={table}")