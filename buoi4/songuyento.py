inputNumberTest = input()
numberTest = int(inputNumberTest)

if(numberTest > 10):
    raise ValueError("Số bộ test, không quá 10.")

inputNumberCheck = input()
numberCheck = int(inputNumberCheck)

if(numberCheck <=1 or numberCheck > 10000):
    raise ValueError("so " + inputNumberCheck + " khong hop le")

def  prime_check(numberTest, numberCheck):
    print(numberTest, numberCheck)





prime_check(numberTest, numberCheck)


