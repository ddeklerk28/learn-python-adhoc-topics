fruits = ["apples", "bananas", "cherries"]

fruits = [fruit.upper() for fruit in fruits]
print(fruits)

bits = [False, True, False, False, True, False, False, True]

bits = [1 if bit == True else 0 for bit in bits]
print(bits)

my_string = "HelloMyNameIsDirk"
my_string = "".join(
    [i if i.lower() == i else " " + i for i in my_string]
    )[1:]
print(my_string)