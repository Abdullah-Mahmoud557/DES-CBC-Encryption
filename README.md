# DES Encryption in CBC Mode (from scratch)

A Python implementation of the **Data Encryption Standard (DES)** block cipher in **Cipher Block Chaining (CBC)** mode, written from scratch with no crypto libraries. Built as a two-person security course project (Lakshy Rupani and Abdullah Mahmoud).

## What's implemented
- **DES round function:** initial permutation, 32→48-bit expansion, XOR with the round key, the 8 S-box substitutions, P-box permutation, and final permutation
- **Feistel structure:** left/right halves swapped across rounds
- **CBC mode:** each plaintext block is XORed with the previous ciphertext block, starting from a random 64-bit initialisation vector
- **Helpers:** text↔binary conversion and padding the message to a multiple of 64 bits

Every intermediate value (after expansion, XOR, S-boxes and so on) is printed, so the notebook can be followed step by step as a teaching aid.

## Run
Open `DataGaurds.ipynb` in Jupyter or VS Code and run the cells in order. The last cells encrypt a sample message and print each block.

## Limitations
This is an educational implementation, not for real use. DES is obsolete (56-bit keys), the notebook implements encryption only, and padding uses random bits rather than a standard scheme like PKCS#7.
