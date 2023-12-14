#!/usr/bin/python3

import math
import sys

def description():
    print("USAGE")
    print("    ./103cipher message key flag")
    print()
    print("DESCRIPTION")
    print("    message   a message, made of ASCII characters")
    print("    key       the encryption key, made of ASCII characters")
    print("    flag      0 for the message to be encrypted, 1 to be decrypted")

def good_round(nb):
    if nb > -0.01 and nb < 0:
        nb = nb * -1
    return nb

def is_num(c):
    if c in "0123456789":
        return 1
    return 0

def nb_spaces(str):
    nb = 0

    for c in str:
        if c == " ":
            nb += 1
    return nb

def multiplie_matrix(m1, m2):
    result = [[sum(m1[i][k] * m2[k][j] for k in range(len(m1[0]))) for j in range(len(m2[0]))] for i in range(len(m1))]
    return result

def print_matrix(m):
    liste_ligne = []
    nb_columns = len(m[0])
    for i in range(len(m)):
        for j in range(nb_columns):
            liste_ligne.append(m[i][j])
        print("\t".join( str(round(elt, 3)) for elt in liste_ligne))
        liste_ligne = []

def print_encrypted_matrix(m):
    liste = []
    nb_columns = len(m[0])
    for i in range(len(m)):
        for j in range(nb_columns):
            liste.append(m[i][j])
    print(" ".join(str(elt) for elt in liste))

def print_decrypted_matrix(m):
    liste = []
    nb_columns = len(m[0])
    for i in range(len(m)):
        for j in range(nb_columns):
            liste.append(m[i][j])
    print("".join(chr(round(elt)) for elt in liste))

def get_key_matrix(key):
    size_matrix = math.sqrt(len(key))
    size_matrix = math.ceil(size_matrix)
    key_matrix = [[0 for loop in range(size_matrix)] for loop in range(size_matrix)]
    j = 0
    i = 0
    for k in range(len(key)):
        if j >= size_matrix:
            i += 1
            j = 0
        key_matrix[i][j] = ord(key[k])
        j += 1
    return key_matrix

def get_message_matrix(message, nb_columns):
    nb_lines = math.ceil(len(message) / nb_columns)
    message_matrix = [[0 for loop in range(nb_columns)] for loop in range(nb_lines)]
    j = 0
    i = 0
    for k in range(len(message)):
        if j >= nb_columns:
            i += 1
            j = 0
        message_matrix[i][j] = ord(message[k])
        j += 1
    return message_matrix

def get_encrypted_message_matrix(message, nb_columns):
    nb_lines = math.ceil((nb_spaces(message) + 1) / nb_columns)
    message_matrix = [[0 for loop in range(nb_columns)] for loop in range(nb_lines)]
    j = 0
    i = 0
    nb = ""
    for k in range(len(message)):
        if is_num(message[k]):
            nb += message[k]
        elif message[k] == " ":
            if j >= nb_columns:
                i += 1
                j = 0
            message_matrix[i][j] = int(nb)
            nb = ""
            j += 1
        else:
            exit(84)
    if j >= nb_columns:
        i += 1
        j = 0
    message_matrix[i][j] = int(nb)
    nb = ""
    j += 1
    return message_matrix

    

def print_final_encrypted(key_matrix, encrypted_matrix):
    print("Key matrix:")
    print_matrix(key_matrix)
    print()
    print("Encrypted message:")
    print_encrypted_matrix(encrypted_matrix)

def print_final_decrypted(key_matrix, decrypted_matrix):
    print("Key matrix:")
    print_matrix(key_matrix)
    print()
    print("Encrypted message:")
    print_decrypted_matrix(decrypted_matrix)

def get_sub_matrix(m, i, j):
    return([row[:j] + row[j+1:] for row in (m[:i]+m[i+1:])])

def get_trans_matrix(m):
    tmp = [[0 for _ in range(len(m))] for _ in range(len(m))]
    for i in range (len(m)):
        for j in range (len(m)):
            tmp[i][j] = m[j][i]
    return tmp

def get_matrix_det(m):
    if len(m) == 1:
        return m[0][0]
    if len(m) == 2:
        return m[0][0]*m[1][1]-m[0][1]*m[1][0]
    det = 0
    for c in range (len(m)):
        det += ((-1)**c * m[0][c] *get_matrix_det(get_sub_matrix(m,0,c)))
    return det

def get_matrix_inverse(m):
    det = get_matrix_det(m)
    if len(m) == 2:
        return [[m[1][1]/det, -1*m[0][1]/det],
                [-1*m[1][0]/det, m[0][0]/det]]
    cofac = []
    for i in range (len(m)):
        cofac_i = []
        for j in range (len(m)):
            sub_matrix = get_sub_matrix(m,i,j)
            cofac_i.append(((-1)**(i+j))*get_matrix_det(sub_matrix))
        cofac.append(cofac_i)
    cofac = get_trans_matrix(cofac)
    for i in range (len(cofac)):
        for j in range (len(cofac)):
            cofac[i][j] = cofac[i][j]/det
    return cofac

if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        description()
        exit(0)
    if len(sys.argv) != 4:
        exit(84)
    if len(sys.argv[3]) > 1 or (sys.argv[3] != '0' and sys.argv[3] != '1'):
        exit(84)
    if (sys.argv[3] == '0'):
        key_matrix = get_key_matrix(sys.argv[2])
        message_matrix = get_message_matrix(sys.argv[1], len(key_matrix[0]))
        encrypted_matrix = multiplie_matrix(message_matrix, key_matrix)
        print_final_encrypted(key_matrix, encrypted_matrix)
    if (sys.argv[3] == '1'):
        key_matrix = get_key_matrix(sys.argv[2])
        key_matrix = get_matrix_inverse(key_matrix)
        print(1)
        message_matrix = get_encrypted_message_matrix(sys.argv[1], len(key_matrix[0]))
        print(2)
        decrypted_matrix = multiplie_matrix(message_matrix, key_matrix)
        print_final_decrypted(key_matrix, decrypted_matrix)
