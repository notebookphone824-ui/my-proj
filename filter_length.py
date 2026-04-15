def parse_fasta(file_path):
    sequences = []
    with open(file_path, 'r') as f:
        seq = ''
        header = ''
        for line in f:
            line = line.strip()
            if line.startswith('>'):
                if seq:
                    sequences.append((header, seq))
                header = line
                seq = ''
            else:
                seq += line
        if seq:
            sequences.append((header, seq))
    return sequences

def filter_by_length(sequences, min_length):
    filtered = []
    for header, seq in sequences:
        clean_seq = ''.join(c for c in seq if c.upper() in 'ATCG')
        if len(clean_seq) >= min_length:
            filtered.append((header, seq))
    return filtered

def write_fasta(sequences, output_path):
    with open(output_path, 'w') as f:
        for header, seq in sequences:
            f.write(header + '\n')
            # write seq in lines of 60 chars
            for i in range(0, len(seq), 60):
                f.write(seq[i:i+60] + '\n')

input_file = r'c:\Users\dellextra\Documents\COI_raw.fasta'
output_file = r'c:\Users\dellextra\Documents\filtered.fasta'
min_length = 500

sequences = parse_fasta(input_file)
filtered_sequences = filter_by_length(sequences, min_length)

write_fasta(filtered_sequences, output_file)

print(f"Filtered {len(filtered_sequences)} sequences out of {len(sequences)} with minimum length {min_length}.")
print(f"Output written to {output_file}.")
