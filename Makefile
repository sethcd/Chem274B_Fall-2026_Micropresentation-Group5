# makefile variables
ENV_NAME = debruijn
DATA = data/SRR001666.fasta
K = 8
.PHONY: environment data run test clean

# create the environment
environment:
	conda env create -f environment.yml

# only retrieve first 1000 sequence instead of the whole dataset
data:
	mkdir -p data
	conda run -n $(ENV_NAME) fastq-dump --fasta 0 --split-spot -X 1000 -O data SRR001666

# run the demo
run:
	conda run -n $(ENV_NAME) python run.py $(DATA) $(K)

# remove generated files
clean:
	rm -rf __pycache__