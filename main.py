from modules.parser import Parser_Validator
from modules.strands import Complementary_String_Generator
Fasta = ">Gene_01\nATGC"
Parsed_Data = Parser_Validator(Fasta)
if Parsed_Data is not None:
        Strand_Data = Complementary_String_Generator(Parsed_Data["sequence"])
        print(Strand_Data)