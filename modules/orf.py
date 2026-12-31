
CODON_MAP = {
    "UUU": "F", "UUC": "F",
    "UUA": "L", "UUG": "L",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "UAU": "Y", "UAC": "Y",
    "UGU": "C", "UGC": "C",
    "UGG": "W",

    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAU": "H", "CAC": "H",
    "CAA": "Q", "CAG": "Q",
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",

    "AUU": "I", "AUC": "I", "AUA": "I",
    "AUG": "M",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAU": "N", "AAC": "N",
    "AAA": "K", "AAG": "K",
    "AGU": "S", "AGC": "S",
    "AGA": "R", "AGG": "R",

    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAU": "D", "GAC": "D",
    "GAA": "E", "GAG": "E",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G"
}

STOP_CODONS = {"UAA", "UAG", "UGA"}


def find_orfs(strands_dict, codon_map=CODON_MAP):

    result = []

    strands = [
        (strands_dict["forward"], "forward"),
        (strands_dict["reverse_complement"], "reverse_complement")
    ]

    for dna, strand_name in strands:

        if not isinstance(dna, str):
            continue

        rna = dna.upper().replace("T", "U")

        if any(base not in "AUCG" for base in rna):
            continue

        for frame in range(3):

            i = frame

            while i + 2 < len(rna):

                codon = rna[i:i + 3]

                if codon == "AUG":

                    j = i + 3
                    stop_found = False

                    while j + 2 < len(rna):

                        stop_codon = rna[j:j + 3]

                        if stop_codon in STOP_CODONS:

                            stop_found = True
                            break

                        j += 3

                    if stop_found:

                        protein = ""

                        for k in range(i, j, 3):

                            current_codon = rna[k:k + 3]
                            protein += codon_map[current_codon]

                        result.append({
                            "sequence": protein,
                            "strand": strand_name,
                            "start_pos": i
                        })

                        i = j

                i += 3

    return result
