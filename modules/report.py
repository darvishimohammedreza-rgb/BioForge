def getmw(filter):
    return filter["mw"]

def report(filters):
    if not filters:
        return "No valid proteins found."
    
    x=sorted(filters,key=getmw,reverse=True)
    reshte=f"======= BioForge Analysis Report ======={"\n"}ID | Length | MW (kDa) | Strand"

    
    for p in x:
        mwk=f"{p["mw"]/1000:.2f}"
        line = f"{p['protein_id']} | {p['length']} | {mwk} | {p['strand']}"
        reshte += "\n" + line

    return reshte
print(report([{'protein_id': 'BFG_001', 'length': 5, 'mw': 552.69,
'strand': 'forward'}]))