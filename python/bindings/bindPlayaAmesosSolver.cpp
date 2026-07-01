#include <pybind11/pybind11.h>

namespace py = pybind11; 
using namespace Sundance;
using namespace Playa;

PYBIND11_MODULE(amesos, m, py::mod_gil_not_used()) {
    /* Binding for PlayaAmesosSolver.cpp */
    py::class_<PlayaAmesosSolver, PyPlayaAmesosSolver, py::smart_holder>(m,"PlayaAmesosSolver")
        .def(py::init<const ParameterList&>());
}