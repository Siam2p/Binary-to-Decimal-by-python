
binary_code = ""

def main_calculation():
    def decimal_calculation():
        decimal_value = int(input("Enter Decimal Value: "))


        def binary_value(code):
            global binary_code
            binary_code = binary_code + code



        while True:
            if decimal_value % 2 == 1:
                decimal_value = decimal_value-1
                decimal_value = decimal_value/2
                binary_value("1")
                if decimal_value == 0:
                    print(binary_code[::-1])
                    break
            else:
                decimal_value = decimal_value/2
                binary_value("0")


    def binary_calculation():
        binary_value = input("Enter Decimal Value: ")
        decimal = 0
        for x in binary_value:
            decimal = decimal*2+int(x)
        print(decimal)


    uiser = str(input("What kind of values do you have [1.Decilam or 2.Binary]?: "))

    if uiser.lower() == "decimal" or uiser.lower() == "1.decilam" or uiser == "1":
        decimal_calculation()

    elif uiser.lower() == "binary" or uiser.lower() == "2.binary" or uiser == "2":
        binary_calculation()

    else:
        print("Your reference is invalid")


true = True

while true:
    main_calculation()
    uiser_aremant = input("Agen You Convart Decimal To Binary Or Binary to Decimal? [Yes/No] : ")
    if uiser_aremant.lower() == "no":
        print("Thank you have a good day!")
        true = False
    elif uiser_aremant.lower() == "yes":
        true = True
    else:
        print("Your input invalid!")
        true = False


# decimal_value = int(input("Enter Decimal Value: "))

# binary_code = ""

# def binary_value(code):
#     global binary_code
#     binary_code = binary_code + code



# while True:
#     if decimal_value % 2 == 1:
#         decimal_value = decimal_value-1
#         decimal_value = decimal_value/2
#         binary_value("1")
#         if decimal_value == 0:
#             print(binary_code[::-1])
#             break
#     else:
#         decimal_value = decimal_value/2
#         binary_value("0")

    
# binary = "11000001011001000100000100"
# decimal = 0
# for x in binary:
#     decimal = decimal*2+int(x)
# print(decimal)




