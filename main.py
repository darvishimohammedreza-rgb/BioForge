from modules.parser import Parser_Validator
from modules.strands import Complementary_String_Generator
from modules.orf import find_orfs
from modules.weight import calculate_weights
from modules.filter_annotator import filter_proteins
from modules.report import report

Fasta = ">demo\nAGCT NNN ATGAAA GCATTTGGGTAG GTC"

parsed_data = Parser_Validator(Fasta)

if parsed_data is None:
    print("Invalid FASTA input.")
else:
    strands = Complementary_String_Generator(parsed_data["sequence"])

    if strands is None:
        print("Invalid DNA sequence.")
    else:
        orfs = find_orfs(strands)
        weighted = calculate_weights(orfs)
        filtered = filter_proteins(weighted)
        print(report(filtered))
