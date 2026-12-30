from modules.filter_annotator import filter_proteins

proteins = [
    {"length": 4, "mw": 499},
    {"length": 4, "mw": 500},
    {"length": 4, "mw": 501},
    {"length": 4, "mw": 200000},
    {"length": 4, "mw": 200001},
    {"length": 3, "mw": 600}
]

result = filter_proteins(proteins)

assert len(result) == 3

assert result[0]["mw"] == 500
assert result[1]["mw"] == 501
assert result[2]["mw"] == 200000

assert result[0]["protein_id"] == "BFG_001"
assert result[1]["protein_id"] == "BFG_002"
assert result[2]["protein_id"] == "BFG_003"

print("All tests passed")
