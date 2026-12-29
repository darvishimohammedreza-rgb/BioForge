def Complementary_String_Generator(Sequence):

    Complement = ""

    Base_Pairs = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }

    for Base in Sequence:
        Complement += Base_Pairs[Base]

    Reverse_Complement = Complement[::-1]

    return {
        "forward": Sequence,
        "reverse_complement": Reverse_Complement
    }