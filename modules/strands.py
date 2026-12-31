
def Complementary_String_Generator(Sequence):

    if not isinstance(Sequence, str):
        return None

    Sequence = Sequence.strip().upper().replace(" ", "")

    if not Sequence:
        return None

    if any(base not in "ATCG" for base in Sequence):
        return None

    Complement_Table = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }

    Complement = ""

    for base in Sequence:
        Complement += Complement_Table[base]

    
    Reverse_Complement = Complement[::-1]

    
    return {
        "forward": Sequence,
        "reverse_complement": Reverse_Complement
    }
