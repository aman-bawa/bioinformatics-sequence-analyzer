from utils import my_generator
from models import Sequence
from database import fasta
from reports import analysis_report
from api import fetch_genes_information,gen_report


def create_obj():
    valid_data = []
    invalid_data = []
    for line in fasta:
        try:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                parts = line.split()
                sequence_id = parts[0][1:]
                organism = parts[1]
            else:
                sequence = line
                obj = Sequence(sequence_id, organism, sequence)
                valid_data.append(obj)
        except ValueError as err:
            invalid_data.append(line)
    return valid_data, invalid_data


def functional_programming(valid_data):
    li_gc_content = list(map(lambda obj: obj.gc_content(), valid_data))
    organisms = list(map(lambda obj: obj.organism, valid_data))
    sequence_id = list(map(lambda obj: obj.seq_id, valid_data))
    id_organisms = list(zip(sequence_id, organisms))
    from functools import reduce

    total_length = reduce(lambda acc, item: acc + len(item.sequence), valid_data, 0)
    long_seq = []
    long = list(filter(lambda item: len(item.sequence) > 31, valid_data))
    for i in long:
        long_seq.append(i.seq_id)

    return li_gc_content, id_organisms, total_length, long_seq


def comprehension(valid_data):
    high_gc = [char.seq_id for char in valid_data if char.gc_content() > 70]
    id_length = {char.seq_id: len(char.sequence) for char in valid_data}
    unique_organism = {char.organism for char in valid_data}
    return high_gc, id_length, unique_organism


def statistics(valid_data, li_gc_content, total_length):
    total_sequence = len(valid_data)
    average_gc = sum(li_gc_content) / total_sequence
    average_length = total_length / total_sequence
    longest_sequence = max(valid_data, key=lambda x: len(x.sequence))
    shortest_sequence = min(valid_data, key=lambda x: len(x.sequence))
    count_ecori = 0
    count_bamhi = 0
    count_hindii = 0
    count_start_codon = 0
    count_stop_codon = 0
    for each_obj in valid_data:
        if Sequence.has_ecori(each_obj):
            count_ecori += 1
        if Sequence.has_bamhi(each_obj):
            count_bamhi += 1
        if Sequence.has_hindii(each_obj):
            count_hindii += 1
        if Sequence.start_codon(each_obj):
            count_start_codon += 1
        if Sequence.stop_codon(each_obj):
            count_stop_codon += 1

    return (
        total_sequence,
        average_gc,
        average_length,
        longest_sequence,
        shortest_sequence,
        count_ecori,
        count_bamhi,
        count_hindii,
        count_start_codon,
        count_stop_codon,
    )


def main():
    valid_data, invalid_data = create_obj()
    li_gc_content, id_organisms, total_length, long_seq = functional_programming(
        valid_data
    )
    high_gc, id_length, unique_organism = comprehension(valid_data)
    (
        total_sequence,
        average_gc,
        average_length,
        longest_sequence,
        shortest_sequence,
        count_ecori,
        count_bamhi,
        count_hindii,
        count_start_codon,
        count_stop_codon,
    ) = statistics(valid_data, li_gc_content, total_length)
    report = analysis_report(
        li_gc_content,
        id_organisms,
        total_length,
        long_seq,
        high_gc,
        id_length,
        unique_organism,
        total_sequence,
        average_gc,
        average_length,
        longest_sequence,
        shortest_sequence,
        count_ecori,
        count_bamhi,
        count_hindii,
        count_start_codon,
        count_stop_codon,
    )
    g = my_generator(valid_data)
    for i in g:
        print(i)
    gene_obj=fetch_genes_information()
    for objs in gene_obj:  # calling api.py
        print(gen_report(objs))

    with open("analysis_report.txt", "w") as myfile:
        myfile.write(report)


if __name__ == "__main__":
    main()
