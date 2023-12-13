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

def multiplie_matrix(m1, m2):
    result = [[sum(m1[i][k] * m2[k][j] for k in range(len(m1[0]))) for j in range(len(m2[0]))] for i in range(len(m1))]
    return result
    
def print_matrix(m):
    liste_ligne = []
    nb_columns = len(m[0])
    for i in range(len(m)):
        for j in range(nb_columns):
            liste_ligne.append(m[i][j])
        print("\t".join( str(elt) for elt in liste_ligne))
        liste_ligne = []

def print_encypted_matrix(m):
    liste = []
    nb_columns = len(m[0])
    for i in range(len(m)):
        for j in range(nb_columns):
            liste.append(m[i][j])
    print(" ".join( str(elt) for elt in liste))
        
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

def print_final(key_matrix, encrypted_matrix):
    print("Key matrix:")
    print_matrix(key_matrix)
    print()
    print("Encrypted message:")
    print_encypted_matrix(encrypted_matrix)
    
    
if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        description()
    if len(sys.argv) != 4:
        exit(84)
    if len(sys.argv[3]) > 1 or (sys.argv[3] != '0' and sys.argv[3] != '1'):
        exit(84)
    key_matrix = get_key_matrix(sys.argv[2])
    message_matrix = get_message_matrix(sys.argv[1], len(key_matrix[0]))
    encrypted_matrix = multiplie_matrix(message_matrix, key_matrix)
    print_final(key_matrix, encrypted_matrix)
