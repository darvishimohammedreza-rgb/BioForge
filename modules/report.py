def getmw(filter):
    return filter["mw"]

def report(filter):
    if not filter:
        return "No valid proteins found."
    
    x=sorted(filter,key=getmw,reverse=True)
    reshte=f"======= BioForge Analysis Report ======={"\n"}ID | Length | MW (kDa) | Strand"


    for p in x:
        mwk=f"{p["mw"]/1000:.2f}"

    return f"{reshte}{"\n"}{p['protein_id']} | {p['length']} | {mwk} | {p['strand']}"

