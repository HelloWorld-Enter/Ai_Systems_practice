def waves_demo(seconds,hz,include_end=False):
    n = seconds*hz
    n = int(round(n))
    if include_end:
        n += 1
    return n

def main():
    s=[0,0.5,4]
    for i in s:
        assert waves_demo(i,64) == i*64,"不加首尾点的时候，应该为8Hz！"
        print(f"64Hz下{i}秒的点数为{waves_demo(i,64)}")
        

if __name__=="__main__":
    main()
