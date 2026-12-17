def rm(a):
    b=[]
    for i in range(len(a)):
        if abs(a[i]) > 4:
            b.append(i)
    if b != None:
        print(b)
    else:
        print("None")

def hour_to_min(hour):
    minutes = hour*60
    return minutes

# seconds的单位是s。hz的单位是hz
def sample_count(seconds,hz,include_end=False):
    count = seconds*hz
    count = int(round(count))
    if include_end:
        count += 1
    return count


def main():
    b = [3,4,5,1,2]
    rm(b)
    hour = 60
    print(f"{hour}等于{hour_to_min(hour)}")
    seconds = 60
    hz = 1200
    print(f"采样时长{seconds},采样率{hz},采样的点数{sample_count(seconds,hz)}")

if __name__ == "__main__":
    main()