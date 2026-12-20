# https://www.geeksforgeeks.org/dsa/quadratic-probing-in-hashing/

def quadProbing(table, tsize, arr):
    n = len(arr)

    for i in range(n):
        # Hash function
        hv = arr[i] % tsize

        # Place directly if slot is empty
        if table[hv] == -1:
            table[hv] = arr[i]
        else:
            # Quadratic probing in case of collision
            for j in range(1, tsize + 1):
                # Compute new index using quadratic probing
                t = (hv + j * j) % tsize

                # Place element if new slot is empty
                if table[t] == -1:
                    table[t] = arr[i]
                    break


if __name__ == "__main__":
    arr = [50, 700, 76, 85, 92, 73, 101]
    tsize = 11
    table = [-1] * tsize
    quadProbing(table, tsize, arr)
    print(" ".join(map(str, table)))
    # Output:
    # 73 -1 101 -1 92 -1 50 700 85 -1 76 

# Time Complexity: O(n * l),
#  n: Number of the inserted elements (the length of the array)
#  l: The size of the hash table