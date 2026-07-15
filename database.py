try:
    with open("sample.fasta") as f:
        fasta = f.readlines()
except FileNotFoundError as err:
    print(f"file not found{err}")
except IOError as err:
    print(f"file cannot be accessed{err}")
