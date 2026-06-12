Elliot Markström Stenhammar

1. Read data from input file
2. Transform data into list of easy to work with objects
3. Construct adjacency graph where each atom points to a list of possible neighbours.
    - Possible neighbours are determined based on the cartesian distance of consecutive alpha-carbon atoms being approximately 3.8Å, with a tolerance of 0.1.
    - This tolerance was chosen because I found a paper online which calculated the standard deviation of the distance being 0.04, which makes a tolerance of 0.1 capture ~99% of cases.
4.1. For the first problem, I do a simple linear search/trace of the data with, choosing the starting atom/terminus as one of the atoms having only one possible neighbour.
4.2. For the second problem, I do a depth first search with pruning based on the pseudo valence angle between 3 consecutive alpha-carbon atoms.
    - Termini are chosen in the same way as in problem 1 just that every potential startpoint is explored not just one.
    - If an impossible/improbable angle is found the search branch is immediately terminated, effectively narrowing the search space allowing for execution in a reasonable time.
    - The range of acceptable angles is between 75 and 155 degrees because that's what I found just searching for answers online.
    - I did not perform any analysis of what typical angles were on my own although I probably should have since the information online was very inconsistent.