<div align="center">

# 103cipher
### Epitech - Mathematics | Year 1

![Language](https://img.shields.io/badge/language-Python-blue?style=for-the-badge)
![Year](https://img.shields.io/badge/year-2023-lightgrey?style=for-the-badge)
![Grade](https://img.shields.io/badge/grade-23%2F31_tests-yellow?style=for-the-badge)

</div>

Hill cipher implementation in Python. Encrypt a message by treating it as a matrix of ASCII values and multiplying it by a key matrix. Decrypt by computing the key matrix inverse and multiplying back. The project is essentially applied linear algebra: matrix multiplication, determinants, and matrix inversion by cofactor expansion.

## Usage

```bash
./103cipher message key flag
# flag: 0 = encrypt, 1 = decrypt
```

```
$ ./103cipher "hello" "abcdefghi" 0
Key matrix:
97	98	99
100	101	102
103	104	105

Encrypted message:
76296 76792 77288 ...
```

## How it works

**Encryption:** the key string is laid out row-by-row into a square matrix (padded with zeros if needed). The message characters are converted to their ASCII values and arranged into a matrix with `ceil(n/key_size)` rows. Multiplying `message_matrix × key_matrix` produces the ciphertext as space-separated integers.

**Decryption:** the key matrix is inverted using the cofactor/adjugate method — compute the determinant recursively via cofactor expansion, build the cofactor matrix, transpose it, and divide each element by the determinant. The ciphertext integers are parsed back into a matrix, multiplied by the inverse key, and the resulting floats are rounded and converted back to characters via `chr()`.

**Matrix inverse (general case):**
```
inverse(M) = transpose(cofactor_matrix(M)) / det(M)
```
For 2x2 it uses the direct formula. For larger matrices it recurses through cofactor expansion.

## A few things worth noting

Encryption passed all tests; decryption scored 0%. The math is correct in principle, but floating-point rounding errors accumulate during matrix inversion — by the time the decrypted values are rounded back to character codes, they're off by one or more for longer messages. A proper Hill cipher implementation would work in modular arithmetic (mod 256) instead of real-number linear algebra, which would avoid the precision issues entirely.

The key matrix is always square, with size `ceil(sqrt(len(key)))`. If the key length isn't a perfect square, the remaining cells are filled with 0.

---

Built as part of my Epitech curriculum (Promo 2028).
Check the rest of my projects at [github.com/FLOWleplusbeau](https://github.com/FLOWleplusbeau).
