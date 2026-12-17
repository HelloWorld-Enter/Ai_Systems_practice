# import math
# a=[1,0,-1,0]
# b=[0,1,0,-1]
# a_sq = sum([x**2 for x in a])
# b_sq = sum([x**2 for x in b])
# c = sum([x**2 for x in a+b])
# print(f"向量a的平方为{a_sq}")
# print(f"向量b的平方为{b_sq}")
# print(f"向量a和向量b相加之后的平方和为{c}")
# c1=math.sin(2*math.pi*1/4)
# print(f"每秒 8 点生成 1 Hz 的波，手算四分之一个周期处振幅的数值为{c1}")

#写函数按 sin(2πft) 计算振幅。以每秒 8 点生成 1 Hz 的波，手算四分之一个周期处的值并对照输出。
import math

def amplitude(f,t):
    return math.sin(2*math.pi*f*t)

fs = 8
f = 1
t = 1/f

sample=[amplitude(f,n/fs) for n in range(fs)]

handvalue = 1
defvalue=amplitude(f,t/4)
idx=round(t/4*fs)

print(f"手算：sin(2π·1·0.25) = sin(π/2) = {handvalue}")
print(f"函数输出：{defvalue:.12f}")
print(f"索引为{idx},对应的采样点值为{sample[idx]:.12f}")
print(f"采样点值与手算值的差值为{abs(sample[idx]-handvalue):.12f}")

clean=[0.0 if abs(x) < 1e-12 else x for x in sample]
print(f"采样点值清理后为{clean}")

check_indices = [0, 2, 4, 6]
expected = [0.0, 1.0, 0.0, -1.0]
tolerance = 1e-9


for idx, exp in zip(check_indices, expected):
    actual = sample[idx]
    err = abs(actual - exp)

    if exp == 0.0:
        ok = abs(actual) < tolerance       # 零附近用绝对误差
    else:
        ok = err < tolerance

    print(f"第 {idx} 点：实际={actual:.12f}，期望={exp}，绝对误差={err:.3e}，{'通过' if ok else '失败'}")
    assert ok, f"第 {idx} 点验收失败"

print("验收通过")


