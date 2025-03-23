# Decision Log

This file records architectural and implementation decisions using a list format.
2025-03-23 00:31:43 - Log of updates made.

*

## 2025-03-23: Object-Oriented Model Structure

### Decision
* Implement each physics system type (orbital, sphere, disc) as a separate Python class
* Create a potential base class for common functionality across systems
* Use pure Python implementation without external dependencies where possible

### Rationale
* Separate classes provide clear encapsulation of each system type's properties
* Object instantiation model matches the requirement for "instantiation of an object of a certain type"
* A base class can provide common precision handling and output formatting
* Pure Python implementation ensures maximum portability

### Implementation Details
* Each system class will accept specific parameters on initialization:
  * Orbital: m1, m2, r1, r2, r_o
  * Sphere: radius, mass, rotational_frequency (optional)
  * Disc: various properties including rotational frequency
* Classes will implement property calculations using Newtonian/Keplerian equations
* All numerical outputs will be formatted in scientific notation
* Input precision will determine output precision (garbage in, garbage out principle)

## 2025-03-23: Precision Handling Strategy

### Decision
* Use Python's Decimal type for high-precision calculations
* Store physical constants with maximum reasonable precision
* Dynamically determine output precision based on input precision
* Format all outputs in scientific notation (e.g., 1.2345678e-6)

### Rationale
* Decimal type provides better precision control than floating point
* Project requirements specify "utilize maximum precision" and "preserve at least the precision of input values"
* Scientific notation is explicitly required in the specification

### Implementation Details
* Create a constants module with high-precision physical constants
* Implement precision detection from input values
* Develop formatting utility for consistent scientific notation output
* Include precision preservation logic in all calculation methods