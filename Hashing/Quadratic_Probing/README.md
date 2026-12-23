We have already discussed linear probing implementation.
+ Linear probing performs better with memory locality (in CPU caches)
> Why? Because the memory fetcher likes to fetch adjacent components of data, and fetching a line with a lot of empty cells is not desired. 

## Quadratic probing
Quadratic probing is an open-addressing scheme where we look for the i2'th slot in the i'th iteration if the given hash value x collides in the hash table.

How is Quadratic Probing done? 

Let hash(x) be the slot index computed using the hash function.

If the slot hash(x) % S is full, then we try (hash(x) + 1*1) % S.
If (hash(x) + 1*1) % S is also full, then we try (hash(x) + 2*2) % S.
If (hash(x) + 2*2) % S is also full, then we try (hash(x) + 3*3) % S.
This process is repeated for all the values of i until an empty slot is found.

Example:
![picture 1](Quadratic-Probing-1.webp)
![picture 2](Quadratic-Probing-2.webp)
![picture 3](Quadratic-Probing-3.webp)
![picture 4](Quadratic-Probing-4.webp)


Look at the `simple_quadratic_probing.py` to see the first way to write quadratic probing insertion
[This](simple_quadratic_probing.py) implementation of quadratic probing does not guarantee that we will always be able to use a hash table empty slot. It might happen that some entries do not get a slot even if there is a slot available.
Let's consider the input array [21, 10, 32, 43, 54, 65, 87, 76] and a table size 11; we get the output as [10, -1, 65, 32, 54, -1, -1, -1, 43, -1, 21] which means the items 87 and 76 never get a slot. To make sure that elements get filled, we need to have a higher table size.

> Why? Because e.g. j^2 mod 11 covers only these numbers: {0, 1, 3, 4, 5, 9}. (You can write down some `j`'s and figure out that point)

## Triangular number probing
A hash table can be fully utilized using the below idea.

Iterate over the hash table to next power of 2 of table size. For example if table size is 11, then iterate 16 times.  And iterate over the hash table using the below formula 

hash(x) =  [hash(x)  + (j + j*j)/2] % (Next power of 2 of table size)

Look at the [`triangular_number_probe.py`](triangular_number_probe.py) to see how it works

The complexity for these two algorithms are the same; the triangular number probe avoids the mentioned exception.

> How does the triangular number avoid that? Let's show the theorem behind that:
#### Claim:
Let`m = 2^k`. Consider the sequence:
```
T(j) = j(j+1)/2 , j=1,2,...,m
```
`T(1), T(2), ..., T(m)` is a permutation of `{0,1,2,...,m}`

To see the proof, you can check the [link](https://math.stackexchange.com/questions/3491464/triangular-numbers-textmod-2n-as-a-permutation-of-0-1-2-dots-2n-1?noredirect=1&lq=1#1)

## Where to choose
+ High load factors: When the load factor exceeds about 50%.
+ Frequent Deletions

## Real-world use cases
+ Compiler symbol tables
+ Python Dict and Sets
+ Embedded systems and game engines

The complexity of the algorithm is commented in the code. For more reading, you can see [this paper](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.103/LIPIcs.ICALP.2024.103.pdf#1)

### Resources:
+ GeeksforGeeks website
+ YT video: "Quadratic Probing for Conflict Resolution in Hash Tables" from Arpit Behayani [(link)](https://www.youtube.com/watch?v=F-8pWiJv8ik)
