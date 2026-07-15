import requests


class Gene:
    def __init__(self, id, name, entrezgene, symbol):
        self.id = id
        self.name = name
        self.entrezgene = entrezgene
        self.symbol = symbol

def fetch_genes_information():
    gene_input = input("Enter Gene ")
    genes = gene_input.split()
    gene_obj = []
    for gene in genes:
        response = requests.get(f"https://mygene.info/v3/query?q={gene}")
        data = response.json()
        if not data["hits"]:
            print(f"no result found for {gene}")
            continue
        first_data = data["hits"][0]
        gen = Gene(
            first_data["_id"],
            first_data["name"],
            first_data["entrezgene"],
            first_data["symbol"],
        )
        gene_obj.append(gen)
    return gene_obj


def gen_report(gene):
    return (
        f"==============================\n"
        f" ID: {gene.id}\n"
        f" Name: {gene.name}\n"
        f" Symbol: {gene.symbol}\n"
        f" Entrez Gene: {gene.entrezgene}\n"
    )

