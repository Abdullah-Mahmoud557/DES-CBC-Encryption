from des import cbc_encrypt #import from des library

# Test the function
plaintext = "Hello DES"
key = "133457799BBCDFF1"
iv = "AABB09182736CCDD"

# Call the function
result = cbc_encrypt(plaintext, key, iv)
print(result)
#