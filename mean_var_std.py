import numpy as np


def calculate(initial_list):
    dict= {
    'mean': [],
    'variance': [],
    'standard deviation': [],
    'max': [],
    'min': [],
    'sum': []
    }
    if len(initial_list)!=9:
        raise ValueError("The value has wrong format")
    arr=np.array(initial_list,dtype=float)
    arr=arr.reshape(3,3)
    print(arr)
    print(arr.shape)
    
    dict['mean'].append(np.mean(arr, axis=0).tolist())
    dict['mean'].append(np.mean(arr, axis=1).tolist())
    dict['mean'].append(float(np.mean(arr)))
    
    dict['variance'].append(np.var(arr, axis=0).tolist())
    dict['variance'].append(np.var(arr, axis=1).tolist())
    dict['variance'].append(float(np.var(arr)))
    
    dict['standard deviation'].append(np.std(arr, axis=0).tolist())
    dict['standard deviation'].append(np.std(arr, axis=1).tolist())
    dict['standard deviation'].append(float(np.std(arr)))
    
    dict['max'].append(np.max(arr, axis=0).tolist())
    dict['max'].append(np.max(arr, axis=1).tolist())
    dict['max'].append(float(np.max(arr)))
    
    dict['min'].append(np.min(arr, axis=0).tolist())
    dict['min'].append(np.min(arr, axis=1).tolist())
    dict['min'].append(float(np.min(arr)))
    
    dict['sum'].append(np.sum(arr, axis=0).tolist())
    dict['sum'].append(np.sum(arr, axis=1).tolist())
    dict['sum'].append(float(np.sum(arr)))
    print(dict)
    
