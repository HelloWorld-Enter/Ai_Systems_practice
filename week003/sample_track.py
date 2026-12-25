def Finding_duplicate_sample(sample):
    count={}
    result=[]
    for index,i in enumerate(sample):
        count[i] = count.get(i,0)+1
        if count[i] == 2:
            result.append(index)
    return result



def main():
    sample=[2,3,2,5,3,5]
    result=Finding_duplicate_sample(sample)
    print(result)


if __name__ == "__main__":
    main()