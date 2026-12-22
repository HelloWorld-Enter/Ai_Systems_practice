import math

def check_data(data):
    for i,value in enumerate(data):
        if value == '':
            print(f"Found empty string at index {i+1}")
        else:
            print(f"Value at index {i+1} is: {value}")

def check_data_try(data):
    for i,value in enumerate(data):
        try:
            float_value = float(value)
            if math.isnan(float_value):
                print(f"Value at index {i+1} is NaN")
            else:
                print(f"Value at index {i+1} is: {float_value}")
        except ValueError:
            print(f"Value at index {i+1} is not a number: {value}")
            
def main():
    data = ['1.2','','bad','0','-3']
    check_data(data)
    check_data_try(data)

if __name__ == "__main__":
    main()