from Bio import SeqIO
from Bio.Alphabet import generic_protein

def fasta2genbank(file_name):
	file_path = f"./fasta/{file_name}.fasta"
	seq_handle = SeqIO.parse(file_path, "fasta", alphabet=generic_protein)

	print("Input File:")
	print(f"  {file_name}.fasta")
	print("Sequence Identifiers:")

	records = []
	for seq_rec in seq_handle:
		splitted_id = seq_rec.id.split("|")
		seq_rec.id = splitted_id[3]
		seq_rec.name = splitted_id[4][:16]
		print(f"  {seq_rec.id} = {seq_rec.name}" )
		records.append(seq_rec)

	count = SeqIO.write(records, f"./output/{file_name}.gp", "genbank")
	print(f"-- Converted {count} Record(s).")
	print();

file_names = ["LYSC_CHICK", "CALM1_HUMAN", "MYG_HUMAN"]
for file_name in file_names:
	fasta2genbank(file_name)
