# Universe and fuzzy sets
X = [10, 20, 30, 40, 50]

A = {10: 0.2, 20: 0.5, 30: 0.8, 40: 1.0, 50: 0.6}
B = {10: 0.7, 20: 0.4, 30: 0.6, 40: 0.3, 50: 0.9}

# Fuzzy operations
union = {}
intersection = {}
complement = {}
difference = {}
algebraic_sum = {}
bounded_sum = {}

for x in X:
    union[x] = max(A[x], B[x])
    intersection[x] = min(A[x], B[x])
    complement[x] = round(1 - A[x], 2)
    # Difference keeps the part of A outside B's membership.
    difference[x] = round(min(A[x], 1 - B[x]), 2)
    algebraic_sum[x] = round(A[x] + B[x] - A[x] * B[x], 2)
    bounded_sum[x] = round(min(1, A[x] + B[x]) , 2)

print("Union:", union)
print("Intersection:", intersection)
print("Complement:", complement)
print("Difference:", difference)
print("Algebraic Sum:", algebraic_sum)
print("Bounded Sum:", bounded_sum)

# Support, Core and Height
support = [x for x in X if A[x] > 0]
core = [x for x in X if A[x] == 1]
height = max(A.values())

print("Support:", support)
print("Core:", core)
print("Height:", height)

# Alpha Cuts
alpha = 0.5

alpha_cut = [x for x in X if A[x] >= alpha]
strong_cut = [x for x in X if A[x] > alpha]

print("Alpha Cut:", alpha_cut)
print("Strong Alpha Cut:", strong_cut)

# ============================================================================
# Universe
X = ['x1', 'x2', 'x3']
Y = ['y1', 'y2', 'y3']

# Fuzzy Relation
R = {
    ('x1','y1'): 0.2, ('x1','y2'): 0.8, ('x1','y3'): 0.5,
    ('x2','y1'): 0.6, ('x2','y2'): 0.4, ('x2','y3'): 0.9,
    ('x3','y1'): 0.3, ('x3','y2'): 0.7, ('x3','y3'): 0.1
}
print("Fuzzy Relation:", R)
# Selection is not in the given pdf , maine daala hai just in case 
# Selection
alpha = 0.5
selection = {k : v for k, v in R.items() if v >= alpha}
print("Selection:", selection)

# Projection
projection_X = {}
projection_Y = {}

for x in X:
    projection_X[x] = max(R[(x, y)] for y in Y)

for y in Y:
    projection_Y[y] = max(R[(x, y)] for x in X)

print("Projection X:", projection_X)
print("Projection Y:", projection_Y)

# Cylindrical Extension
extension = {}
# Extend each X projection value across every Y value.
for x in X:
    for y in Y:
        extension[(x, y)] = projection_X[x]

print("Cylindrical Extension:", extension)