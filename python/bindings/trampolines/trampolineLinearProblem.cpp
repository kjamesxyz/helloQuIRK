#include <pybind11/pybind11.h>

namespace py = pybind11;
using namespace Sundance;

class PyLinearProblem : public LinearProblem, public py::trampoline_self_life_support {
    public: 
        using LinearProblem::LinearProblem;

        /* Trampoline for getRHS() */
        Array<Vector<double>> getRHS() override { 
            PYBIND11_OVERRIDE(
                Array<Vector<double>>,  //return type
                LinearProblem,          //parent class
                getRHS,                 //C++ function
                                        //Argument(s)
            );
        }
};