from linalg import * 
import numpy as np 

spds = ScipyDirectSolver()
A = np.random.rand(3,3) 
b = np.random.rand(3,1)

soln_state = spds._solve(A,b)