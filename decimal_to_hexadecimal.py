def convert_decimal_to_hexadecimal(decimal_num:int)->str:
    if decimal_num < 0:
        raise ValueError("decimal number can not be nagative")
    if decimal_num == 0:
        return 0
    hexadecimal_str = " "
    hexa_digit = "0123456789ABCDEF"
    
    while decimal_num > 0:
        remainder = decimal_num % 16
        hexadecimal_str = hexa_digit[remainder] + hexadecimal_str
        decimal_num = decimal_num //16
        
    return hexadecimal_str
         
if __name__ == "__main__":
    try:
        decimal_num:int = int(input("enter a decimal number: "))
        hexadecimal_str = convert_decimal_to_hexadecimal(decimal_num)
        print(hexadecimal_str)
    except Exception as e:
        print(type(e).__name__)
        print(str(e))