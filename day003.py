import math

def mix(a,b):
    if len(a) != len(b):
        raise ValueError("Both lists must have the same length.")
    else:
        result = []
        for i in range(len(a)):
            result.append(a[i] + b[i])
        return result

def main():
    a = [1, 4, 9]
    b = [16, 25, 36]
    result = mix(a, b)
    print(result)

if __name__ == "__main__":
    main()