#include "VEHExampleSrc.hpp"
#include "PlayaOut.hpp"
#include "PlayaTabs.hpp"
#include <iostream>

namespace Sundance {

double root2(double initGuess) {
	
	using namespace Playa;
	using std::endl;
	using std::setw; 
	using std::setprecision;

	

	double x0 = initGuess;
	Tabs tab;
	Tabs tab1;

	Out::root() << "Computing sqrt(2) with Newton's method" << endl;
	Out::root() << tab << "Initial guess = " << x0 << endl;
	for (int iter=0; iter<10; iter++) {
		double x = 0.5*(x0 + 2.0/x0);
		double dx = ::fabs(x-x0);
		Out::root() << tab1 << "iter=" << setw(4) << iter
			<< " x=" << setw(22) << setprecision(16) << x 
			<< " dx=" << setw(12) << setprecision(4) << dx 
			<< endl;
		if (dx < 1.0e-15) {
			Out::root() << tab << "Converged to "
			<< " x=" << setw(22) << setprecision(16) << x 
			<< " after " << iter+1 << " iterations. Yippee!" << endl;
			return x;
		}
		x0 = x;
	}

	/* If we're here, something has gone wrong */
	return -1;
}

}