## Pseudo-Random Probing

As we've discussed earlier, we want to solve the collision problem for our hash table. The solutions that we've seen since now in the open addressing strategy all stand in one place: Use an OFFSET to avoid collision. But as you saw, the value of the offset varies from an algorithm to another.
In this open addressing probing, we want to use pseudo-random numbers as the offset.
> Why "pseudo"? Because it's impossible to retrieve the data by the random offset.

Like before our hash function is `h(k) = k % l` that l is the length of the hash table.
But what we should do if a collision occurs?
Consider we have an array calld `r`. `r` is a permutation of `1,2,...,l`.
So the offset is now `r[0]`. We look at the `h(k) + r[0]`. If it's empty we put the `k` into that.
But if it isn't, we change the offset to `r[1]` and look at `h(k) + r[1]` again.
Go over the `i` from 1 to `l` to look an empty cell.

> The point is that we should not change the `r` array and it should be constant. As we said in the "Why "pseudo"" note.

Look at the [`ADT`](ADT.py) file to see the detailed implementation

### Resources:
+ Virginia Tech: https://research.cs.vt.edu/AVresearch/hashing/pseudo.php 