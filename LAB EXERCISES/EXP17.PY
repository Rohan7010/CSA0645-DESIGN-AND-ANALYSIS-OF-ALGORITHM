def process_list(lst):

    if lst and all(isinstance(x, int) and x < 0 for x in lst):
        return sorted(lst)
    return lst
print(process_list([])) 
print(process_list([1])) 
print(process_list([7,7,7,7])) 
print(process_list([-5,-1,-3,-2,-4])) 