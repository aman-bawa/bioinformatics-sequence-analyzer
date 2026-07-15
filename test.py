import unittest
from models import Sequence


class Test_models(unittest.TestCase):
    def test_seq_id1(self):
        result = "Seq1"
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        self.assertEqual(obj.seq_id, result)

    def test_seq_id2(self):
        with self.assertRaises(ValueError):
            obj = Sequence("Sequence2", "human", "ATGCTAGC")

    def test_sequence(self):
        with self.assertRaises(ValueError):
            obj = Sequence("Seq1", "human", "ATGCKTAGC")

    def test_length(self):
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        result = Sequence.length(obj)
        self.assertEqual(result, 8)

    def test_gc_content(self):
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        result = Sequence.gc_content(obj)
        self.assertEqual(result, 50)

    def test_reverse(self):
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        result = Sequence.reverse(obj)
        self.assertEqual(result, "CGATCGTA")

    def test_complement(self):
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        result = Sequence.complement(obj)
        self.assertEqual(result, "TACGATCG")

    def test_reverse_complement(self):
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        result = Sequence.reverse_complement(obj)
        self.assertEqual(result, "GCTAGCAT")

    def test_transcribe(self):
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        result = Sequence.transcribe(obj)
        self.assertEqual(result, "AUGCUAGC")

    def test_start_codon(self):
        obj = Sequence("Seq1", "human", "ATGCTAGC")
        result = Sequence.start_codon(obj)
        self.assertEqual(result, True)

    def test_stop_codon(self):
        obj = Sequence("Seq1", "human", "ATGCTATAG")
        result = Sequence.stop_codon(obj)
        self.assertEqual(result, True)

    def test_has_ecori(self):
        obj = Sequence("Seq1", "human", "ATGCGAATTCTAGC")
        result = Sequence.has_ecori(obj)
        self.assertEqual(result, True)

    def test_has_bamhi(self):
        obj = Sequence("Seq1", "human", "ATGCGGATCCTAGC")
        result = Sequence.has_bamhi(obj)
        self.assertEqual(result, True)

    def test_has_hindii(self):
        obj = Sequence("Seq1", "human", "ATGCAAGCTTTAGC")
        result = Sequence.has_hindii(obj)
        self.assertEqual(result, True)


unittest.main()
