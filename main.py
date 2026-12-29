from modules.parser import Parser_Validator
from modules.filter_annotator import filter_proteins
Fasta = ">Gene_01\nATGC"
print(Parser_Validator(Fasta))
