from modules.parser import Parser_Validator
from modules.filter_annotator import filter_proteins
from modules.weight import calculate_weights
from modules.report import report
Fasta = ">Gene_01\nATGC"
print(Parser_Validator(Fasta))
