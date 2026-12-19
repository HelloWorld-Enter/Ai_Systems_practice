import math
## 只用循环和条件写函数，返回所有绝对值严格大于给定阈值的采样索引。先手写三个测试，再运行。 从空文件开始，补一个边界测试并解释复杂度。
def find_indexs(samples, threshold):
    index = []
    for i, sample in enumerate(samples):
        if abs(sample) > threshold:
            index.append(i)
    return index

def main():
    samples = [0.1, -0.5, 0.3, -0.8, 0.2]
    threshold = 0.4
    print(find_indexs(samples, threshold))  # Expected output: [1, 3]

    samples = [0.2, 0.3, 0.1, -0.2]
    threshold = 0.5
    print(find_indexs(samples, threshold))  # Expected output: []

    samples = [-0.6, 0.7, -0.4, 0.5]
    threshold = 0.6
    print(find_indexs(samples, threshold))  # Expected output: [1]

    # Boundary test 边界测试就是边界旁边的数值输入进行测试，通俗易懂（无奈.jpg）
    samples = [0.4, -0.4, 0.5]
    threshold = 0.4
    print(find_indexs(samples, threshold))  # Expected output: [2]

    # White Boundary test
    samples = []
    threshold = 0.4
    print(find_indexs(samples, threshold))  # Expected output: []

if __name__ == "__main__":
    main()

        