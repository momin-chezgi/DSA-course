+ Linear probing performs better with memory locality (in CPU caches)
Why? Because the memory fetcher likes to fetch adjacent components of data, and fetching a line with a lot of empty cells is not desired. 

## Quadratic probing
Quadratic probing is an open-addressing scheme where we look for the i2'th slot in the i'th iteration if the given hash value x collides in the hash table. We have already discussed linear probing implementation.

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


Look at the `first_implementation.cpp` to see the first way to write quadratic probing insertion
[This](first_implementation.cpp) implementation of quadratic probing does not guarantee that we will always be able to use a hash table empty slot. It might happen that some entries do not get a slot even if there is a slot available.
Let's consider the input array [21, 10, 32, 43, 54, 65, 87, 76] and a table size 11; we get the output as [10, -1, 65, 32, 54, -1, -1, -1, 43, -1, 21] which means the items 87 and 76 never get a slot. To make sure that elements get filled, we need to have a higher table size.

### Resources:
+ GeeksforGeeks website
+ YT video: "Quadratic Probing for Conflict Resolution in Hash Tables" from Arpit Behayani [(link)](https://www.youtube.com/watch?v=F-8pWiJv8ik)
