import numpy as np
from scipy import linalg
import sympy as sp
import math

def decompose(input):
    def lexer(input):
        index_list = []
        symbols = []
        for idx, char in enumerate(input):
            
            if idx < len(input)-1:
                #print(idx)

                    if char.isupper() and input[idx+1].islower():
                        #print(input[idx]+input[idx+1])
                        index_list.append([idx,1])
                        symbols.append(input[idx]+input[idx+1])
                    if char.isupper() and not input[idx+1].islower():
                        #print(char)
                        index_list.append([idx,0])
                        symbols.append(input[idx])
            else:
                if input[idx].isupper():
                    #print(char)
                    index_list.append([idx,1])
                    symbols.append(input[idx])
                
        return index_list, symbols
    index_l, symbs = lexer(input)
    def number_check(input, idx_list):
        num_index_list = []
        if idx_list[0][0] != 0:
            if idx_list[0][0]-1 == 0:
                num_index_list.append([0])
            else:
                num_index_list.append([0,idx_list[0][0]-1])
        for n,arr in enumerate(idx_list):
            if n < len(idx_list)-1:
                num_idx =  [sum(arr)+1, idx_list[n+1][0]-1]
                if num_idx[1] - num_idx[0] > 0:
                    num_index_list.append(num_idx)
                elif num_idx[1] == num_idx[0]:
                    num_index_list.append([num_idx[0]])
                else:
                    num_index_list.append([num_idx[0], True])
                    #pass
                    
            if n == len(idx_list)-1:
                if arr[1] == 0 and arr[0]+1 < len(input)-1:
                    num_index_list.append([arr[0]+1, len(input)-1])
                elif arr[1] == 0:
                    num_index_list.append([arr[0]+1])
        
        numbers_list = []
        print(num_index_list)
        for interval in num_index_list:
            num_str = ""
            if len(interval) > 1 and type(interval[1]) != type(True):
                for i in range(interval[0], interval[1]+1):
                    num_str += input[i]
                numbers_list.append(int(num_str))
            if len(interval) > 1 and type(interval[1]) == type(True):
                numbers_list.append(1)
            elif len(interval) == 1:
                if interval[0] != 0:
                    num_str = input[interval[0]]
                    #print(num_str)
                    numbers_list.append(int(num_str))
        
                    
        return numbers_list
    
    
    num_list = number_check(input, index_l)
    #print(symbs, num_list)
    if len(symbs) > len(num_list):
        num_list.append(1)

    return symbs, num_list

test = "2CH3CH3"

class compound():
    def __init__(self):
        self.dic = {
        "Gross" : 0,
        "text" : "",
        "C" : 0,
        "H" : 0,
        "O" : 0,
        "N" : 0,
        "Na" : 0
                }
        
    def __getitem__(self, key):
        return self.dic[key]

    def __setitem__(self, key, value):
        self.dic[key] = value

    def view(self):
        print(self.dic)
    
    def keys(self):
        return self.dic.keys()


    


#print(lexer(test))
#print(number_check(test,lexer(test)[0]))
#print(test[11])
#print(len(test))

dic = {
    "Gross" : 0,
    "text" : "",
    "C" : 0,
    "H" : 0
}



# def element_processing(elements, nums):
#      if len(nums) == len(elements):
#         for elem, n  in zip(elements, nums):
#              if elem in dic.keys():
#                  dic[elem] += n
#                  dic["Gross"] = 1
#      else:
#         for elem, n  in zip(elements, nums[1:]):
#              if elem in dic.keys():
#                  dic[elem] += n 
#                  dic["Gross"] = nums[0]
  

def preprocessor(input):
    compounds = []
    compounds_idx = []
    counter = 0
    #input = input.replace(" ", "")
    for idx, char in enumerate(input):
        if char == "+":
            if counter == 0:
                compounds_idx.append([counter, idx-1])
                counter = idx 
            if counter != 0:
                compounds_idx.append([counter + 1, idx-1])
                counter = idx 
        if idx == len(input)-1 and char != "+":
            if counter == 0:
                compounds_idx.append([counter, idx])
            else:
                compounds_idx.append([counter+1, idx])
                #counter = idx
    print(compounds_idx)
    for interval in compounds_idx:
        temp = ""
        if interval[1] >= interval[0]:
            for i in range(interval[0], interval[1]+1):
                temp += input[i]
            compounds.append(temp)

        #compounds.remove('')
    
    #print(compounds_idx)

    return(compounds)

def create_compounds(input):
    comps = preprocessor(input)
    keys = list(compound().keys())[2:]
    N = len(comps)
    compound_classes = [compound() for _ in range(N)]
    for comp, obj in zip(comps, compound_classes):
        obj["text"] = comp
        elements, nums = decompose(comp)
        if len(nums) == len(elements):
            for elem, n  in zip(elements, nums):
                if elem in keys:
                    print(f"Testing this here {elem}, {n}")
                    obj[elem] += n
                    obj["Gross"] = 1
                    obj["text"] = comp
        else:
            for elem, n  in zip(elements, nums[1:]):
                if elem in keys:
                    print(f"Testing this here {elem}")
                    obj[elem] += n 
                    obj["Gross"] = nums[0]
                    obj["text"] = comp[1:]
    
    return compound_classes


def split_equation(input):
    input = input.replace(" ", "")
    out = input.split("=")
    if len(out) > 2:
        raise ValueError("More than one '=' detected")
    if "=" not in input:
        raise ValueError("Expect '=' to balance equation")
    return out[0], out[1]

#test3 = "2CH3CH3+CH4 = 2CH3CH3+CH4"

test3 = "H2+ O2 = H2O"

test3 = "C8H18 + O2 = H2O + CO2"

test3 = "C8H18 + NaNO2 = CO2 + H2O + N2 + Na2O"
#print(split_equation(test3))

equation_1, equation_2 = split_equation(test3)

#print(preprocessor(equation_2))

#print(equation_1)

RHS = create_compounds(equation_2)
LHS = create_compounds(equation_1)

#print(LHS+RHS)

def balance(LHS, RHS):
    keys = list(compound().keys())[2:]
    print(keys)
    mat = np.zeros((len(keys),len((LHS + RHS))))
    
    for idx, k in enumerate(keys):
        #print(idx)
        for j, obj in enumerate(LHS + RHS):
            mat[idx][j] = obj[k]
   
            if j > len(LHS)-1:
                mat[idx][j] = obj[k] * -1
    B = sp.Matrix(mat)

    print(mat)

    ns = B.nullspace()

    #print(ns)
    bal_vec = sp.zeros(*ns[0].shape)

    #print(bal_vec)
    for vec in ns:
        bal_vec += vec

    return bal_vec

def equation_constructor(LHS, RHS):
    bal_vec = balance(LHS, RHS)
    if np.min(bal_vec) < 1:
        bal_vec = bal_vec/np.min(bal_vec)*3000
    #print(*bal_vec)
    list_gcd = [int(round(val)) for val in bal_vec]
    print(list_gcd)
    gcd = math.gcd(*list_gcd)

    print(gcd)

    if np.min(bal_vec) < 0:
        #pass
        raise ValueError("Cannot Balance")
    eq = LHS + RHS
    for i,num in zip(eq, bal_vec):
        i["Gross"] = round(num,3)
    
    string_eq = ""
    for idx, t in enumerate(eq):
        string_eq += str(round(t["Gross"],3)/gcd)+t["text"] + "+"
        if idx == len(LHS)-1:
            string_eq = string_eq[:-1]
            string_eq += "="

    return(string_eq[:-1])




print(equation_constructor(LHS, RHS))  
#print(decompose("2C"))

        
        
#print(LHS[0].view())

#ns = linalg.null_space(A)






#LHS[0].view()




#element_processing(lexer(test)[1], number_check(test, lexer(test)[0]))

#print(dic)



#preprocessor(test2)

#test_arr = [compound() for _ in range(3)]

#test_arr[1]["C"] = 5

#print(decompose(test))
