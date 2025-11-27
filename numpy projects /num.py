import numpy as np
# creation of od array


arr0 = np.array(100)
print(type(arr0))
print(arr0)

#-----------********8------------------
# creation of 1d array
arr1 = np.array([10,20,30,40])
print(arr1)

#-----------********8------------------

# creation of 1d array2
arr2 = np.array([[10, 20, 30, 40] , [470,89, 50, 60]])
print(arr2)

#-----------********------------------
# attributes of the ndarray

print(arr2.ndim)
print(arr2.shape)
print(arr2.size)
print(arr2.dtype)
print(arr2.itemsize)
print(arr2.nbytes)


#---------------**********------------------
#value = input("data")

ar = np.eye(2)
print(ar)



#---------------**********------------------
#split the numpy array


arr = np.arange(1,11,1)
aran = np.split(arr , 5)
print(aran)
print(type(aran))
''' split function is valid only when the division of array is possible  in  equal parts '''
# split_array is used to split unequal part

arr6 = np.arange(1,11,1)
arn = np.array_split(arr6 , 3)
print(arn)
arn1 = np.hsplit(arr2 , 2)
print(arn1)


#---------------**********------------------
# concatenation methods in numpy

# concatenate needs three  parameters  aar 1 , arr2 , axis ===0 fro column wise merging  and axis === 1 for row concatenate
arrr = np.concatenate((arr2 ,arr6) , 1)
print(arrr)

