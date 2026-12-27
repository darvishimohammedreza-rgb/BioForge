def Parser_Validator(Fasta):
    if not isinstance(Fasta,str) or not Fasta or not Fasta.startswith(">"):
        return None
    Fasta=Fasta.upper()
    Fasta=Fasta.strip()
    Fasta=Fasta.replace(" ","")
    lines = Fasta.splitlines()
    if len(lines) < 2 :
        return None
    ID=lines[0][1:].strip()
    Sequence = lines[1]

    if not ID:
        return None
    Sequence=Sequence.replace(" ","")
    New_Sequence=""
    for i in Sequence:
        if i == "A" or i == "T" or i == "C" or i == "G":
            New_Sequence+=i
    if not New_Sequence:
        return None
    else:
        return {
        "id": ID,
        "sequence": New_Sequence
        }
