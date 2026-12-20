# https://www.geeksforgeeks.org/dsa/quadratic-probing-in-hashing/

# Function to compute the next power
# of 2 greater than or equal to m
def nextPowerOf2(m):
    m -= 1
    m |= m >> 1
    m |= m >> 2
    m |= m >> 4
    m |= m >> 8
    m |= m >> 16
    m += 1
    return m

# Function to perform modified quadratic probing
def quadProbing(table, tsize, arr):

    n = len(arr)

    for i in range(n):
  
        # Hash function
        hv = arr[i] % tsize

        # Place directly if slot is empty
        if table[hv] == -1:
            table[hv] = arr[i]
        else:
  
            # Compute the next power of 2 greater than tsize
            m = nextPowerOf2(tsize)

            # Perform modified quadratic probing
            for j in range(1, m + 1):
  
                # Compute new index using the custom probing formula
                t = (hv + (j + j * j) // 2) % m

                # Skip if out of bounds for original table size
                if t >= tsize:
                    continue

                # Place element if slot is empty
                if table[t] == -1:
                    table[t] = arr[i]
                    break

if __name__ == "__main__":
    arr = [21, 10, 32, 43, 54, 65, 87, 76]
    tsize = 11
    table = [-1] * tsize
    quadProbing(table, tsize, arr)
    print(" ".join(map(str, table)))
    # output: 10 87 -1 -1 32 -1 54 65 76 43 21 
# Time Complexity: O(n * l)
# n: The number of inputs (the length of the array)
# l: The size of the hash table.
