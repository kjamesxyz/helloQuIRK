#include <pybind11/pybind11.h>

namespace py = pybind11; 
using namespace Sundance;

PYBIND11_MODULE(linprob, m, py::mod_gil_not_used()) {
    /* Binding for LinearProblem*/
    py::class_<LinearProblem, PyLinearProblem, py::smart_holder>(m,"LinearProblem")
        .def(py::init<const Mesh&, const Expr&, const Expr&,
            const Expr&, const Expr&, 
            const Playa::VectorType<double>&>())
        .def(py::init<const Mesh&, const Expr&, const Expr&, 
            const Expr&, const Expr&, 
            const Expr&, const Expr&, 
            const Playa::VectorType<double>&>())
        .def(py::init<const Mesh&, const Expr&, const Expr&, 
            const BlockArray&, const BlockArray&, 
            const Expr&, const Expr&>())
        .def("solve", &LinearProblem::solve())
        .def("getRHS", &LinearProblem::getRHS())
        .def("getSingleRHS", &LinearProblem::getSingleRHS())
        .def("getOperator", &LinearProblem::getOperator());
}