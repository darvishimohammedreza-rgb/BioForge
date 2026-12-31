from modules.parser import Parser_Validator
from modules.strands import Complementary_String_Generator
from modules.filter_annotator import filter_proteins
from modules.weight import calculate_weights
from modules.report import report

Fasta = ">Gene_01\nATGC"

Parsed_Data = Parser_Validator(Fasta)

if Parsed_Data is not None:
    Strand_Data = Complementary_String_Generator(Parsed_Data["sequence"])
    print(Strand_Data)

    Protein_Data = filter_proteins(Strand_Data["forward"])
    print(Protein_Data)