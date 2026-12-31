def getmw(filter):
    return filter["mw"]

def report(filters):
    if not filters:
        return "No valid proteins found."
    
    x=sorted(filters,key=getmw,reverse=True)
    reshte="======= BioForge Analysis Report =======\nID | Length | MW (kDa) | Strand"

    
    for p in x:
        mwk=f"{p['mw']/1000:.2f}"
        line = f"{p['protein_id']} | {p['length']} | {mwk} | {p['strand']}"
        reshte += "\n" + line

    return reshte
