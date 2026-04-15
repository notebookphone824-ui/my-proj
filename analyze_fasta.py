def parse_fasta(file_path):
    sequences = []
    with open(file_path, 'r') as f:
        seq = ''
        for line in f:
            line = line.strip()
            if line.startswith('>'):
                if seq:
                    sequences.append(seq)
                seq = line[1:]
            else:
                seq += line
        if seq:
            sequences.append(seq)
    return sequences

file_path = r'c:\Users\dellextra\Documents\COI_raw.fasta'
sequences = parse_fasta(file_path)

print(f"Total sequences: {len(sequences)}")
for i, seq in enumerate(sequences, 1):
    clean_seq = ''.join(c for c in seq if c.upper() in 'ATCG')
    length = len(clean_seq)
    gc_count = clean_seq.upper().count('G') + clean_seq.upper().count('C')
    gc_percent = (gc_count / length) * 100 if length > 0 else 0
    print(f"Sequence {i}: Length: {length}, GC%: {gc_percent:.2f}")