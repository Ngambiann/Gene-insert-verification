#Get raw data
raw_data="AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"
#Read thru the raw data for target sequence
target_sequence=input('Enter target sequence:')
#Give feedback on presence or absence of target sequence
if target_sequence in raw_data:
    print(f'Target sequence ,{target_sequence}, is present')
else:
    print(f'Target sequence ,{target_sequence}, is absent')