# Rainbow circumradii for nine points in an 18 by 18 lattice

Every nine-point set in general position that can be mapped by a similarity into the \(18\times18\) integer grid contains a five-point subset whose ten triangle circumradii are distinct. Here general position excludes collinear triples and concyclic quadruples. This extends the [\(16\times16\) grid case](larger-lattice-extensions.md) of [Erdős Problem 827](https://www.erdosproblems.com/827). The [ten-point construction](ten-point-counterexample.md) shows that the lattice hypothesis cannot be dropped.

## Exact search

The [enumerator](erdos827-grid-check-candidate-sets.cpp) carries an increasing list of admissible next points at each prefix. If point \(p\) is selected, a later candidate \(q\) in that list survives when all newly formed triples, quadruples, and five-subsets involving both \(p\) and \(q\) satisfy the search restrictions. Every new subset with \(q\) that omits \(p\) was already checked when \(q\) entered the parent list. Thus this update produces exactly the points that can next extend the child. The depth-first search prunes any set with a collinear triple, a concyclic quadruple, or a rainbow five. Each pruning condition is inherited by supersets. Exact integer determinants and reduced squared-radius ratios are used throughout.

Translation allows the first chosen point to lie in the first column. As in the original enumeration, representatives at the target size are normalized under translations and the eight square symmetries. Each depth counter includes all admissible prefixes with a point in the first column before any requirement to meet the bottom row.

For the \(18\times18\) grid the complete depth counts starting from the empty prefix are

```text
1 18 5661 879864 88854218 370636060 121809212 4750648 111808 0
```

The last counter is zero even before normalization. In a cross-check at width 12 and target size eight, the revised search reproduced all depth counts and all 683 canonical representatives byte for byte.

```sh
c++ -O3 -std=c++17 -DGRID_WIDTH=18 -DTARGET_SIZE=9 erdos827-grid-check-candidate-sets.cpp -o grid18
./grid18
```
