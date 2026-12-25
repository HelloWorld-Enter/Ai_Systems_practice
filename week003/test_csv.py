import math
import mathdef as md

def test_amplitude():
    fs,f,t = 64, 1, 4
    sample = [md.amplitude(f,n/fs) for n in range(fs*t)]
    assert abs(sample[0] - 0.0) < 1e-12,\
    f"Expected 0.0, got {sample[0]}"

def test_sample_count():
    seconds,hz = 4,64
    assert abs(md.sample_count(seconds,hz)-256.0) < 1e-12,\
    f"Expect 256, got {md.sample_count(seconds,hz)}"


def test_mixed_back():
    fs = 64
    f = 1
    t = 4
    fn = 2
    tn = 4
    sample = [md.amplitude(f,n/fs) for n in range(fs*t)]
    noise = [md.noise_amplitude(fn,n/fs) for n in range(fs*tn)]
    mixed = md.mix(sample,noise)
    assert abs(mixed[3]-(sample[3]+noise[3])) < 1e-12 ,\
        f"Expected {sample[3] + noise[3]}, got {mixed[3]}"
    assert abs(sample[1]-(md.denoise(mixed,noise)[1])) < 1e-12 ,\
        f"Expect 0.0. but not!" 

def find_missing_range(rang):
    for a, b in zip(rang, rang[1:]):
        if b - a > 1:
            start, end = a + 1, b - 1
            print(f"Loss range from {start} to {end}")
            return start, end
    return None, None

def test_missing():
    rang=[1,2,3,4,5,6,7,15,16,17]
    start, end = find_missing_range(rang)
    assert start == 8, f"Except 8, got {start}"
    assert end == 14, f"Except 14, got {end}"