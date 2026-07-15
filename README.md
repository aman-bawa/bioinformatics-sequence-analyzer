# 🧬 Bioinformatics Sequence Analyzer

A Python-based bioinformatics project for parsing FASTA files, analyzing DNA sequences, detecting restriction enzyme sites, generating biological statistics, and retrieving gene information using the MyGene.info API.

---

## Features

* Read and parse FASTA sequence files
* Validate DNA sequences
* Calculate GC content
* Compute reverse and reverse complement sequences
* Generate RNA transcripts
* Detect:

  * Start codons
  * Stop codons
  * EcoRI restriction site
  * BamHI restriction site
  * HindIII restriction site
* Calculate:

  * Average GC content
  * Average sequence length
  * Longest sequence
  * Shortest sequence
* Generate an analysis report
* Fetch real gene information using the MyGene.info API
* Includes unit tests for sequence operations

---

## Project Structure

```
bioinformatics-sequence-analyzer/
│
├── api.py
├── database.py
├── main.py
├── models.py
├── reports.py
├── utils.py
├── sample.fasta
├── test.py
├── analysis_report.txt
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Technologies Used

* Python 3
* Object-Oriented Programming
* Regular Expressions
* Functional Programming

  * map()
  * filter()
  * reduce()
* List, Dictionary and Set Comprehensions
* Generators
* Decorators
* Exception Handling
* Unit Testing (`unittest`)
* REST API (`requests`)

---

## Installation

Clone the repository

```bash
git clone https://github.com/aman-bawa/bioinformatics-sequence-analyzer.git
```

Move into the project

```bash
cd bioinformatics-sequence-analyzer
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

---

## Sample Output

The program generates:

* Sequence statistics
* GC content analysis
* Restriction enzyme detection
* Gene information from MyGene.info
* `analysis_report.txt`

---

## Future Improvements

* Translate DNA into protein sequences
* Motif searching
* ORF prediction
* Multiple sequence alignment support
* Command-line interface (CLI)
* Data visualization using Matplotlib

---

## Author

**Aman Bawa**

BS-MS Student
IISER Thiruvananthapuram

Interested in Bioinformatics, Computational Biology, and Python.
