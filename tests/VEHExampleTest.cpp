#include "HelloSundance.hpp"
#include "VEHExampleSrc.hpp"

using namespace Sundance ;
using namespace Playa ;

int main() {

    helloSundance();

    double rt2 = root2(3.0);
    Out::root() << "sqrt(2.0) = " << rt2 << std::endl;

    double err = ::fabs(rt2 - ::sqrt(2.0));
    double tol = 1.0e-14;
    if (err <= tol) return 0;
    return 1;
}