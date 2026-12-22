import csv

# csv_create(path, fs, f, t, fn, tn) creates a CSV file with clean, noise, and mixed signals based on the provided parameters. 
# It uses the mathdef module to generate the clean and noise signals, mixes them. 
# It writes the results to a CSV file with columns for time, clean signal, noise signal, and mixed signal.
def csv_create(path, fs, f, t, fn, tn):
    import mathdef as md
    clean = [md.amplitude(f,n/fs) for n in range(fs*t)]
    noise = [md.noise_amplitude(fn,n/fs) for n in range(fs*tn)]
    mixed = md.mix(clean,noise)
    
    with open(path, mode='w', newline='') as file:
        fieldnames = ['t', 'clean', 'noise', 'mixed']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for n in range(fs*t):
            writer.writerow({'t':n/fs, 'clean':clean[n], 'noise':noise[n], 'mixed':mixed[n]})
            # print(f"t: {n/fs}, clean: {clean[n]}, noise: {noise[n]}, mixed: {mixed[n]}")

def dict_to_float(row):
    for key in row:
        try:
            row[key] = float(row[key])
        except ValueError:
            print(f"Value for {key} is not a number: {row[key]}")
    return row

def read_sample(path):
    with open(path,mode='r', newline='') as smfile:
        reader = csv.DictReader(smfile)
        row = [dict_to_float(row) for row in reader]
    return row

            

def main():
    fs = 64
    f = 1
    t = 4
    fn = 2
    tn = 4
    csv_create('sample.csv', fs, f, t, fn, tn)
    row = read_sample('sample.csv')
    for r in row:
        print(r)

if __name__ == "__main__":
    main()
