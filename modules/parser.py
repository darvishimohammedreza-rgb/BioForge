
def Parser_Validator(Fasta):
    if not isinstance(Fasta, str) or not Fasta.strip():
        return None

    Fasta = Fasta.strip()
    lines = Fasta.splitlines()

    if not lines[0].startswith(">"):
        return None

    ID = lines[0][1:].strip()

    if not ID:
        return None

    Sequence = "".join(lines[1:]).upper()
    Sequence = Sequence.replace(" ", "")

    New_Sequence = ""

    for i in Sequence:
        if i == "A" or i == "T" or i == "C" or i == "G":
            New_Sequence += i

    if not New_Sequence:
        return None

    return {
        "id": ID,
        "sequence": New_Sequence
    }
