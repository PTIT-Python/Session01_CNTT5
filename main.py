import random as rand

# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def main():
    year, age, name = 2000, 18, "Nguyễn Văn A"
    patient_code = "BN%d%d"% (year, rand.randint(100, 999))
    print(patient_code)
    print(age)
    print(name)
    
    # Hôm qua Lan nói: "Hôm nay trời đẹp quá"
    # Nếu như muốn sử dụng dấu đặc biệt, hãy dùng "\" trước nó
    # print('Nếu như muốn sử dụng \n dấu đặc biệt, hãy dùng "\\" trước nó')
    
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
