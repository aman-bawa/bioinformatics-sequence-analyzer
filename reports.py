from utils import my_decorator


@my_decorator
def analysis_report(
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
):
    return (
        f"Li_gc_content: {li_gc_content}\n"
        f"seq whiich are longer : {long_seq}\n"
        f"using zip:{id_organisms}\n"
        f"total nucleotide in sample.fasta: {total_length}\n"
        f"high gc than 70  : {high_gc}\n"
        f"id_length : {id_length}\n"
        f"unique_organism : {unique_organism}\n"
        f"total sequence in sample.fasta: {total_sequence}\n"
        f"average gc : {average_gc}\n"
        f"average length: {average_length}\n"
        f"longest sequence in sample.fasta: {longest_sequence.seq_id}\n"
        f"shortest sequence in sample.fasta: {shortest_sequence.seq_id}\n"
        f"count_ecori: {count_ecori}\n"
        f"count_bamhi: {count_bamhi}\n"
        f"count_hindii: {count_hindii}\n"
        f"count_start_codon: {count_start_codon}\n"
        f"count_stop_codon: {count_stop_codon}\n"
    )
