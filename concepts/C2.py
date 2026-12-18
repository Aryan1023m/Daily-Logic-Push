#list
a=[10,20,30]
b=a.copy() # Shallow copy creates a new outer list, but the inner list reference is shared from the original list.
            # 'a' keeps pointing to the original list, while 'b' starts pointing to the new outer list.
            # The issue with shallow copy in nested/multidimensional lists is that inner lists are shared (not copied),
            # so modifying an inner list through 'b' also changes the original inner list in 'a'.
            # We resolve this using copy.deepcopy(), which creates new copies of inner lists too.

b.append(40)
print(a)
print(b)
