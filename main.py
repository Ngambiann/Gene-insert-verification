#Get raw data
file_name=input('Enter Dna sequence file name:')
try:
    with open(file_name,'r') as file:
        raw_data=file.read().strip().upper()
except FileNotFoundError:
    print(f'ERROR: Could not find {file_name}. Try again')
    exit()
#Read thru the raw data for target sequence
target_sequence=input('Enter target sequence:').strip().upper()
#Give feedback on presence or absence of target sequence
if target_sequence in raw_data:
    print(f'Target sequence {target_sequence} is present')
else:
    print(f'Target sequence {target_sequence} is absent')