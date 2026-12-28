def filter_proteins(proteins):
    valid_proteins = []

    for protein in proteins:
        if protein["length"] >= 4 and 500 <= protein["mw"] <= 200000:
            valid_proteins.append(protein)

    return valid_proteins
