# Group 5 - De Brujin Graphs and Eulerian Traversal
![E. coli De Bruijn Graph](assets/Figure_1.png)

### Important
The bioconda and sra-tools libraries do not support windows so you need to use Ubuntu or another linux distribution to use this repo successfully.

### Biological Data
Obtained from NCBI Sequence Read Archive (SRA).
- Organism: Escherichia coli K-12 MG1655
- Source: `https://www.ncbi.nlm.nih.gov/sra/SRR001666`
- Format: FASTA

### Setup
#### 1. Create the environment
```bash
make environment
```

#### 2. Download the data
```bash
make data
```

#### 3. Run
```bash
make run
```

*You can also change the k-mer size from its default of 8 to 10 by doing this:*
```bash
make run K=10
```

#### 4. Remove generated files
```bash
make clean
```


### Limitations
Not production scale.
