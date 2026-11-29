# MOBG2143 | Biopython Assignment
• Download three sequence files of your favorite proteins from the NCBI protein database in **fasta** format.  
• By using biopython modules, write a script which **parses the files and prints the sequence identifiers** onto the standard output.  
• The code should finally convert the files to the **genbank** format and store in your computers.  

## Selected Proteins
- Lysozyme
- Calmodulin
- Myoglobin
  
The FASTA files are in the `./fasta` directory.
 
## Notes
- Python 3.12.6 and **Biopython 1.77** were used.
- The NCBI sequence IDs are longer than the LOCUS name limit (16 characters), so `SeqIO.convert()` could not be used directly. Instead, the files are read with `SeqIO.parse()`, the `id` and `name` of each record are shortened, and the records are saved with `SeqIO.write()`.
- Biopython 1.77 gave an error when writing GenBank format, so the FASTA files are parsed with `alphabet=generic_protein`.
