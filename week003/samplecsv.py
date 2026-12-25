import csv
import mathdef as md

# csv_create(path, fs, f, t, fn, tn) creates a CSV file with clean, noise, and mixed signals based on the provided parameters. 
# It uses the mathdef module to generate the clean and noise signals, mixes them. 
# It writes the results to a CSV file with columns for time, clean signal, noise signal, and mixed signal.
# file creation
def csv_create(path, fs, f, t, fn, tn):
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

# file copy with missing values
def make_missingpy_copy(src,drt,blank_line=3,blank_field='mixed'):
    with open(src,mode='r',newline='') as smfile,\
        open(drt,mode='w',newline='') as outfile:
        reader = csv.DictReader(smfile)
        fieldnames = reader.fieldnames
        writer = csv.DictWriter(outfile,fieldnames=fieldnames)
        writer.writeheader()
        for row in reader:
            if reader.line_num == blank_line:
                row[blank_field] = 'None'
            writer.writerow(row)

# Convert dictionary values to float, handling exceptions for non-convertible values.
def dict_to_float(row,line_num=None):
    for key in row:
        try:
            row[key] = float(row[key])
        except (ValueError, TypeError):
            where = f" at line {line_num}" if line_num is not None else "line number not provided"
            print(f"Value for {key} can't be converted to float{where}. Original value: {row[key]}")
    return row

# Read a CSV file and convert its rows to dictionaries with float values, handling exceptions for non-convertible values.
def read_sample(path):
    try:
        smfile = open(path,mode='r', newline='')
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
            
    with smfile:
        reader = csv.DictReader(smfile)
        rows = [dict_to_float(row, reader.line_num) for row in reader]
    return rows       
   

def main():
    # fs = 64
    # f = 1
    # t = 4
    # fn = 2
    # tn = 4
    # csv_create('sample.csv', fs, f, t, fn, tn)
    make_missingpy_copy('sample.csv','sample_missing.csv',blank_line=3,blank_field='mixed')
    row = read_sample('sample_missing.csv')
    for row in row:
        print(row)


if __name__ == "__main__":
    main()
