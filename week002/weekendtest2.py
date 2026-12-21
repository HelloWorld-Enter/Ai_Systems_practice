def sum_of_square(a):
    return sum([x**2 for x in a])

def sum_of_square_of_two(a,b):
    return sum([x**2 for x in a+b])

def mix(a,b,pinjie=False):
    if len(a) != len(b):
        raise ValueError("Both lists must have the same length")
    else:
        match pinjie:
            case True:
                return a+b
            case False:
                result = []
                for i in range(len(a)):
                    result.append(a[i]+b[i])
                return result

        