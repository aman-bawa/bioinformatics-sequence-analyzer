class Sequence:
    def __init__(self, seq_id, organism, sequence):
        import re

        pattern = re.compile(r"^Seq\d+$")
        if pattern.match(seq_id):
            self.seq_id = seq_id
        else:
            raise ValueError("Invalid Sequence Id")
        self.organism = organism
        self.organism = organism
        check_seq = re.compile("^[ACGT]+$")
        if check_seq.fullmatch(sequence):
            self.sequence = sequence
        else:
            raise ValueError("Invalid Sequence")

    def length(self):
        leng = len(self.sequence)
        return leng

    def gc_content(self):
        g = self.sequence.count("G")
        c = self.sequence.count("C")
        leng = len(self.sequence)
        return ((g + c) / leng) * 100

    def reverse(self):
        rev = self.sequence[::-1]
        return rev

    def complement(self):
        compl = ""
        for i in self.sequence:
            if i == "A":
                compl += "T"
            elif i == "C":
                compl += "G"
            elif i == "G":
                compl += "C"
            elif i == "T":
                compl += "A"
        return compl

    def reverse_complement(self):
        compl = Sequence.complement(self)
        rev_compl = compl[::-1]
        return rev_compl

    def transcribe(self):
        transcribe_seq = ""
        for i in self.sequence:
            if i == "A":
                transcribe_seq += "A"
            if i == "C":
                transcribe_seq += "C"
            if i == "G":
                transcribe_seq += "G"
            if i == "T":
                transcribe_seq += "U"
        return transcribe_seq

    def start_codon(self):
        import re

        pattern = re.compile(r"^ATG")
        if pattern.match(self.sequence):
            return True

    def stop_codon(self):
        import re

        pattern = re.compile(r"(TAA|TAG|TGA)$")
        if pattern.search(self.sequence):
            return True
        return False

    def has_ecori(self):
        if "GAATTC" in self.sequence:
            return True
        return False

    def has_bamhi(self):
        if "GGATCC" in self.sequence:
            return True
        return False

    def has_hindii(self):
        if "AAGCTT" in self.sequence:
            return True
        return False
