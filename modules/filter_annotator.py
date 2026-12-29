def filter_proteins(proteins):
    valid_proteins = []
    counter = 1
    for protein in proteins:
        if protein["length"] >= 4 and 500 <= protein["mw"] <= 200000:
            protein["protein_id"] = f"BFG_{counter:03d}"
            valid_proteins.append(protein)
            counter += 1
    return valid_proteins
