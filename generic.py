import sys
import os


def numbers_to_lp():
    """
    Fonction principale
    """
    file_out, tab = open_files()
    write_obj_function(file_out, tab)
    write_equations(file_out, tab)
    write_integrality(file_out, tab)
    write_free(file_out, tab)
    file_out.close()

def open_files():
    """
    Vérifie les arguments de la commande
    """
    if(len(sys.argv) <= 2):
        print("Problème nombre d'arguments")
        return -1
    file_in = open(sys.argv[1], 'r')
    file_out = open(sys.argv[2], 'w')
    tab = []
    for elem in file_in:
        tab.append(elem.split())
    file_in.close()
    return file_out, tab
    
def write_obj_function(file_out, tab):
    """
    Écriture de la fonction objectif
    """
    file_out.write("max: ")
    for i in range(2, len(tab)):
        if(i != 2): file_out.write("+")
        file_out.write(f"{tab[i][-1]}{tab[i][0]}")
    file_out.write(";\n")

def write_equations(file_out, tab):
    """
    Écriture d'équations
    """
    for j in range(1,len(tab[2])-1):
        for i in range(2, len(tab)):
            if(i != 2): file_out.write("+")
            file_out.write(f"{tab[i][j]}{tab[i][0]}")
        file_out.write(f" <= {tab[1][j-1]};\n")

def write_integrality(file_out, tab):
    """
    Ajoute la contrainte d'intégralité si besoin
    """
    for i in range(3,len(sys.argv)):
        if(sys.argv[i] == "-int"):
            file_out.write("int ")
            for i in range(2, len(tab)):
                if(i != 2): file_out.write(", ")
                file_out.write(f"{tab[i][0]}")
            file_out.write(";")

def write_free(file_out, tab):
    """
    Retire la contrainte de non-négativivté si besoin
    """
    for i in range(3,len(sys.argv)):
        if(sys.argv[i] == "-free"):
            file_out.write("free ")
            for i in range(2, len(tab)):
                if(i != 2): file_out.write(", ")
                file_out.write(f"{tab[i][0]}")
            file_out.write(";")

def write_solve_args(command_line):
    """
    Ajoute l'écriture du pivot si besoin
    """
    tab_args = ["-t", "-d", "-R", "-S0"]
    for i in range(3,len(sys.argv)):
        for arg in tab_args:
            if(sys.argv[i] == arg):
                command_line += f" {arg}"
    return command_line
            

def display_result():
    """
    Affiche le résultat lisible de lp_solve
    """
    file_res = open("tmp.txt", 'r')
    for elem in file_res : 
        if "unbounded" in elem : 
            print(elem)
        if "Value of objective function:" in elem : 
            print(f"opt = {float(elem.split()[4])}")
        if "P" in elem and float(elem.split()[1]) != 0 :
            print(f"{elem.split()[0]} = {elem.split()[1]}")
    file_res.close()


def lp_to_result():
    """
    Applique l'algo du simplexe puis affiche les résultats de la manière lisible
    """
    command_line = f"lp_solve {sys.argv[2]} > tmp.txt"
    command_line = write_solve_args(command_line)

    os.system(command_line)
    display_result()
    os.system(f'rm tmp.txt')

if __name__ == "__main__":
    numbers_to_lp()
    lp_to_result()
