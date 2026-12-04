# Group 5 - De Bruijn Graphs and Eulerian Traversal

## Project Description

This project explores the De Bruijn graph data structure and the Eulerian path algorithm in the context of de novo genome assembly. The implementation described here generates a simulated set of reads from a nucleotide sequence, decomposes them into k-mers, and constructs a directed multigraph represented as an adjacency list. An Eulerian path is then identified using depth-first search (DFS) with backtracking, allowing for the reconstruction of the original sequence.

![E. coli De Bruijn Graph](assets/Figure_1.png)

### Prerequisites

- Linux or Windows Subsystem for Linux (WSL2)
- Conda (Anaconda or Miniconda)
- GNU Make

>[!IMPORTANT]
>This project relies on the bioconda and sra-tools libraries, which do not support Windows. Windows users should execute this project within a WSL2 environment.

### Biological Data
Obtained from NCBI Sequence Read Archive (SRA).
- **Organism**: Escherichia coli K-12 MG1655
- **Sequencing Platform**: Illumina
- **Accession ID**: [SRR001666](https://www.ncbi.nlm.nih.gov/sra/SRR001666)
- **Format**: FASTA

### Setup

A makefile has been included for ease of use. Example usage is detailed below:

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

The implementation here is not appropriate for real short-read sequencing data (FASTQ), as real data that would be presented to a production grade assembler contains sequence IDs, quality scores, separator information and sequenced nucleotide fragments encoded. Additionally, real sequencing data contains sequencing errors, highly repetitive regions, variable coverage, all of which must be accounted for. This is beyond the scope what this project intended to explore.


Our implementation uses DFS with exhaustive backtracking as it's mode of traversing the graph and finding a Eulerian path. We acknowledge that this is a naive approach, and while simple to understand, is extremely inefficient and has, in the worst-case, O(N!) runtime complexity since so many edge orderings are explored. This is sufficient for an educational demonstration, but would not scale effectively to real-world sequencing datasets.

A more scalable implementation could employ [Hierholzer's algorithm](https://en.wikipedia.org/wiki/Eulerian_path#Hierholzer's_algorithm), which identifies an Eulerian travesal in O(V + E) time.
