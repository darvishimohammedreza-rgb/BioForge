
def Complementary_String_Generator(Sequence):

    if not isinstance(Sequence, str):
        return None

    Sequence = Sequence.strip().upper().replace(" ", "")

    if not Sequence:
        return None

    Valid_Bases = {"A", "T", "C", "G"}

    if not set(Sequence).issubset(Valid_Bases):
        return None

    Base_Pairs = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }
    Complement = ""

    for Base in Sequence:
        Complement += Base_Pairs[Base]

    Reverse_Complement = Complement[::-1]

    return {
        "forward": Sequence,
        "complement": Complement,
        "reverse_complement": Reverse_Complement
    }
