def read_fasta(filename: str) -> list[str]:
    """
    Read DNA sequences from a FASTA file.
    """
    reads = []
    sequence = ""

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            # start of a new read
            if line.startswith(">"):
                if sequence:
                    reads.append(sequence)

                sequence = ""

            # store the sequence
            else:
                sequence += line.upper()

        # store the final read
        if sequence:
            reads.append(sequence)

    return reads
