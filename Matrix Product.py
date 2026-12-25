import time

print("Welcome to the Matrix Calculator!")
time.sleep(0.25)

matrix_type = input('''Is the matrix a
1 . 2x2
2 . 2x1 
''')

print(f"The grid of the matrix is {matrix_type}")

time.sleep(0.25)
is_2x1 = False
is_2x2 = False
if matrix_type == "2x1":
    is_2x1 = True
    print("Then we need total 3 co-ordinates / 6 numbers.")
    cons_type2x1 = int(input("Do you want to use 1.co-ordinates or 2.numbers? (Select 1 or 2) : "))
elif matrix_type == '2x2': 
    is_2x2 = True
    print("Then we need total 4 co-ordinates / 8 numbers.")
    cons_type2x2 = int(input("Do you want to use 1.co-ordinates or 2.numbers? (Select 1 or 2) : "))


if is_2x1 == True:
    if cons_type2x1 == 1:
        print("First we will take two co-ordinates for M2. Then one co-ordinates for M1. M1's each co-ordinate will be multiplied by the M2.")
        time.sleep(0.5)
        i_hat_x = int(input("First co-ordinates of M2, the î's 𝓍 : ")) 
        i_hat_y = int(input("First co-ordinates of M2, the î's 𝑦 : "))
        j_hat_x = int(input("Second co-ordinates of M2 the ĵ's 𝓍 : "))
        j_hat_y = int(input("Second co-ordinates of M2 the ĵ's 𝑦 : "))
        print("So the M2 matrix looks like this:")
        time.sleep(0.25)
        print(f'''   [{i_hat_x}    {j_hat_x}]
   [{i_hat_y}    {j_hat_y}]''')
        x = int(input("Third co-ordinates of M1, x: "))
        y = int(input("Third co-ordinates of M1, y: "))
        print("So the M1 matrix looks like this:")
        time.sleep(0.25)
        print(f'''   [{x}]
   [{y}]''')
        time.sleep(1)

        print("The calculation looks like this:")
        print(f'''   [{i_hat_x}    {j_hat_x}]          [{x}]
   [{i_hat_y}    {j_hat_y}]     X    [{y}]
   ''')

        print("The final Vector [v]: ")

        Vector_1x = x * i_hat_x 
        Vector_1y = x * i_hat_y
        Vector_2x = y * j_hat_x
        Vector_2y = y * j_hat_y

        final_Vector_x = Vector_1x + Vector_2x
        final_Vector_y = Vector_1y + Vector_2y

        print("Final Vector:")
        print(f'''    [{final_Vector_x}]
    [{final_Vector_y}]''')


if is_2x2 == True:
    if cons_type2x2 == 1:
        print("First we will take two co-ordinates for M2. Then one co-ordinates for M1. M1's each co-ordinate will be multiplied by the M2.")
        time.sleep(0.5)
        i1_hat_x = int(input("First co-ordinates of M2, the î's 𝓍 : ")) 
        i1_hat_y = int(input("First co-ordinates of M2, the î's 𝑦 : "))
        j1_hat_x = int(input("Second co-ordinates of M2 the ĵ's 𝓍 : "))
        j1_hat_y = int(input("Second co-ordinates of M2 the ĵ's 𝑦 : "))
        print("So the M2 matrix looks like this:")
        time.sleep(0.25)
        print(f'''   [{i1_hat_x}    {j1_hat_x}]
   [{i1_hat_y}    {j1_hat_y}]''')
        i2_hat_x = int(input("First co-ordinates of M1, the î's 𝓍 : ")) 
        i2_hat_y = int(input("First co-ordinates of M1, the î's 𝑦 : "))
        j2_hat_x = int(input("Second co-ordinates of M1 the ĵ's 𝓍 : "))
        j2_hat_y = int(input("Second co-ordinates of M1 the ĵ's 𝑦 : "))
        print("So the M2 matrix looks like this:")
        time.sleep(0.25)
        print(f'''   [{i2_hat_x}    {j2_hat_x}]
   [{i2_hat_y}    {j2_hat_y}]''')
        time.sleep(1)

        print("The calculation looks like this:")
        print(f'''   [{i1_hat_x}    {j1_hat_x}]          [{i2_hat_x}    {j2_hat_x}]           
   [{i1_hat_y}    {j1_hat_y}]     X    [{i2_hat_y}    {j2_hat_y}]''')

        print("The final Vector [v]: ")

        vector_1x1 = i2_hat_x * i1_hat_x 
        vector_1y1 = i2_hat_x * i1_hat_y
        vector_2x1 = i2_hat_y * j1_hat_x
        vector_2y1 = i2_hat_y * j1_hat_y

        vector_1x2 = j2_hat_x * i1_hat_x 
        vector_1y2 = j2_hat_x * i1_hat_y
        vector_2x2 = j2_hat_y * j1_hat_x
        vector_2y2 = j2_hat_y * j1_hat_y

        final_vector_x1 = vector_1x1 + vector_2x1
        final_vector_y1 = vector_1y1 + vector_2y1

        final_vector_x2 = vector_1x2 + vector_2x2
        final_vector_y2 = vector_1y2 + vector_2y2

        print("Final Vector:")
        print(f'''    [{final_vector_x1}    {final_vector_x2}]
    [{final_vector_y1}    {final_vector_y2}]''')
