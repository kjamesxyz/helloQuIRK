from abc import ABC, abstractmethod 
from interfaces import NamedObject, State

import numpy as np 
import numpy.linalg as npla
import scipy.sparse as sp
import scipy.sparse.linalg as spla

class LinearSolverState(State):
    '''
    Base class to obtain information from LinearSolvers.
    Child of State class that requires a success, soln, and error attribute. 
    '''
    def __new__(cls, **kwargs):
        return super(LinearSolverState,cls).__new__(cls)
    
    def __init__(self, name="SomeLinearSolverState", success=False, soln=None, error=None, **kwargs):
        super().__init__(name, **kwargs)
        self.success = success
        self.soln = soln
        self.error = error

    def __str__(self):
        return f'{self.name}: \n \t success={self.success} \n \t, soln={self.soln}, \n \t error={self.error}'

class LinearSolver(NamedObject, ABC):
    '''
    Base class for all Linear Solvers
    '''
    def __init__(self, name='SomeSolver', **kwargs):
        super().__init__(name, **kwargs)

    def __str__(self):
        return f'QuIRKy LinearOperator: {self._name}'

    @abstractmethod
    def _solve(self, A, b):
        '''
        Each linear solver will need to define its own solve method. 
        The method will take left-hand and right-hand sides of equation.
        The method will return a LinearSolverState
        See ScipyDirectSolver for example
        '''
        pass


class ScipyDirectSolver(LinearSolver):
    '''
    Wrapper for scipy and numpy's linear solve methods. 
    This is not very efficient at the moment and could be made more elegent.
    Better dispatch to spsolve could be done to avoid scipy inefficiency warnings
    '''

    def __new__(cls,*args,**kwargs):
        return super(ScipyDirectSolver,cls).__new__(cls)
    
    def __init__(self, name='scipy direct solver', **kwargs):
        super().__init__(name, **kwargs)

    def _solve(self,A,b,sparse=False):
        '''
        Will attempt to run matching scipy/numpy direct solve.
        If successful, returns a state with success=True, soln=soln
        Otherwise, returns a state with success=False, e:error msg
        '''
        sds_state = LinearSolverState()
        try:
            if not isinstance(A, (sp.spmatrix,sp.sparray,np.ndarray,np.matrix)):
                raise TypeError(f'{self.name} expected a scipy/numpy array/matrix, but received {type(A)}')
            
            if sparse and isinstance(A, (sp.spmatrix, sp.sparray)):
                print(f'From ScipyDirectSolver, A = {A}, b = {b}')
                x = spla.spsolve(A,b)
                print(f'From ScipyDirectSolver, x = {x}')
                sds_state._rename("scipy.sparse.linalg.spsolve")
                sds_state.track(success=True, soln=x)
            else: 
                x = npla.solve(A,b)
                sds_state._rename("numpy.linalg.solve")
                sds_state.track(success=True, soln=x)

        except Exception as ex:
            sds_state.track(error=ex)
        
        return sds_state 
    
class CGSolver(LinearSolver):
    def __new__(cls, *args, **kwargs):
        return super(CGSolver,cls).__new__(cls)
    
    def __init__(self, name='CGSolver', maxiters=100, **kwargs):
        super().__init__(name, **kwargs)
        self.maxiters = maxiters 

    def __str__(self):
        return f'QuIRKy conjugate gradients solver: {self._name}'
    
    def _solve(self,A,b):
        cg_state = LinearSolverState()
        cg_state.track(iters=1)
        cg_state.track(maxiters=self.maxiters)

        #pick up from here

        return cg_state
    