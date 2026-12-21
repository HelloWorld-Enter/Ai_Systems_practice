import csv
import math
import mathdef as md


def main():
    fs = 64
    f = 1
    t = 4
    fn = 2
    tn = 4

    clean = [md.amplitude(f,n/fs) for n in range(fs*t)]
    noise = [md.noise_amplitude(fn,n/fs) for n in range(fs*tn)]
    mixed = md.mix(clean,noise)
    
    with open('sample.csv', mode='w', newline='') as file:
        fieldnames = ['t', 'clean', 'noise', 'mixed']
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        for n in range(fs*t):
            writer.writerow({'t':n/fs, 'clean':clean[n], 'noise':noise[n], 'mixed':mixed[n]})

if __name__ == "__main__":
    main()
