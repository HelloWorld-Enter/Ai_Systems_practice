import math
## 只用循环和条件写函数，返回所有绝对值严格大于给定阈值的采样索引。先手写三个测试，再运行。 从空文件开始，补一个边界测试并解释复杂度。
def find_indexs(samples, threshold):
    index = []
    for i, sample in enumerate(samples):
        if abs(sample) > threshold:
            index.append(i)
    return index

def amplitude(f,t):
    return math.sin(2*math.pi*f*t)

def noise_amplitude(a,f,t):
    return a*math.sin(2*math.pi*f*t)

def mix(a,b):
    result = []
    if len(a) !=len(b):
        raise ValueError("Both lists must have the same length")
    else:
        for i in range(len(a)):
            result.append(a[i]+b[i])
        return result

def main():
    fs = 8            #采样率
    f = 1             #信号频率
    t = 1/f           #信号周期
    fn = 2            #噪声频率
    tn = 1/fn         #噪声周期

    signal = [amplitude(f,n/fs) for n in range(fs)]
    noise = [noise_amplitude(0.2,fn,n/fs) for n in range(fs)]
    mixed = mix(signal,noise)
    print("信号为", [round(signal[i],3) for i in range(len(signal))])
    print("噪声为", [round(noise[i],3) for i in range(len(noise))])
    print("混合信号为", [round(mixed[i],3) for i in range(len(mixed))])

    samples = [0.1, -0.5, 0.3, -0.8, 0.2]
    threshold = 0.4
    print(find_indexs(samples, threshold))  # Expected output: [1, 3]

    samples = [0.2, 0.3, 0.1, -0.2]
    threshold = 0.5
    print(find_indexs(samples, threshold))  # Expected output: []

    samples = [-0.6, 0.7, -0.4, 0.5]
    threshold = 0.6
    print(find_indexs(samples, threshold))  # Expected output: [1]

    # Boundary test 
    samples = [0.4, -0.4, 0.5]
    threshold = 0.4
    print(find_indexs(samples, threshold))  # Expected output: [2]

    # Boundary test It's important to test the boundary condition where the sample value is exactly equal to the threshold. In this case, the function should not include the index of the sample that is equal to the threshold, as we are looking for values strictly greater than the threshold.
    samples = []
    threshold = 0.4
    print(find_indexs(samples, threshold))  # Expected output: []

    # The time complexity
    # The time complexity of the find_indexs function is O(n), where n is the number of samples in the input list.
    # The space complexity
    # The space complexity of the find_indexs function is O(k), where k is the number of indices that satisfy the condition (i.e., the number of samples whose absolute values are strictly greater than the threshold). In the worst case, k can be equal to n, leading to a space complexity of O(n).


if __name__ == "__main__":
    main()

        