AMINO_ACID_WEIGHTS = {
    'A': 89.09, 'R': 174.20, 'N': 132.12, 'D': 133.10,
    'C': 121.16, 'E': 147.13, 'Q': 146.15, 'G': 75.07,
    'H': 155.16, 'I': 131.17, 'L': 131.17, 'K': 146.19,
    'M': 149.21, 'F': 165.19, 'P': 115.13, 'S': 105.09,
    'T': 119.12, 'W': 204.23, 'Y': 181.19, 'V': 117.15,
}

def calculate_weights(list_module_3):  #لیست دریافتی از ماژول 3 برای پارامتر تابع
    result=[]
    
    for item in list_module_3:
                
        total_weight=0

        sequence1=item['sequence']
        strand1=item['strand']
        start_pos1=item['start_pos']    
        for letter in sequence1:
            W=AMINO_ACID_WEIGHTS[letter]
            total_weight=total_weight+W
            
            
        length=len(sequence1)            
        mw=total_weight-((length-1)*18.015)    
        
        dict_final={
            'sequence':sequence1,
            'strand':strand1,
            'start_pos':start_pos1,
            'length':length,
            'mw':mw
        }
     
        result.append(dict_final)
    
    
    return result

