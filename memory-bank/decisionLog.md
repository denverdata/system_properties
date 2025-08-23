# Decision Log

This file records architectural and implementation decisions using a list format.
2025-03-24 20:50:00 - Log of updates made.

*

## 2025-03-24 20:50:00 - Unconditional Property Display

### Decision
Remove all conditional display logic from property printing methods, ensuring all properties are always displayed regardless of their values.

### Rationale
- Conditional display creates inconsistent output that can confuse users
- All properties should be shown with their actual values (including zeros)
- Simpler, more predictable output format makes parsing results easier
- Avoids confusion when properties appear/disappear based on calculation results

### Implementation Details
1. Modified print_properties method in UniformSphere class to display all properties unconditionally
2. Used .get() method with default Decimal('0') to safely handle any missing properties
3. Preserved all actual calculations and property values (zero values shown as zeros)
4. Maintained scientific notation formatting for all values

## 2025-03-23 02:34:30 - Data Series Generation and CSV Output

### Decision
Add parameter-based data series generation capabilities with CSV output functionality to all physical system classes.

### Rationale
- Current implementation only supports single-point system property calculations
- Users need to analyze how system properties change across parameter ranges
- CSV output enables integration with external data analysis and visualization tools
- Provides a non-visual way to explore system behavior under varying conditions

### Implementation Details
1. Remove default console output in favor of configurable output methods
2. Implement a general dataset configuration pattern in BasePhysicalSystem
3. Support parameterized property generation with customizable intervals


## 2025-03-24 21:54:48 - Always Display Rotational Properties for UniformDisc

### Decision
Modify the UniformDisc class to always calculate and display rotational properties (frequency, period, angular velocity, and tangential velocity), even when rotation is zero.

### Rationale
- Consistent output regardless of rotation state makes parsing and interpreting results easier
- Zero values for rotational properties are meaningful information that should be displayed
- Tangential velocity is an important derived property for rotating discs
- Clear labeling of rotational properties improves user understanding

### Implementation Details
1. Modify _calculate_properties to always calculate rotational properties with zero as default
2. Add calculation for rotational tangential velocity (v = r × ω)
3. Update print_properties to always display these properties
4. Ensure clear naming convention for all rotational properties
5. Maintain the existing precision and formatting standards


## 2025-03-24 22:11:00 - Improve Vibrational Frequency Formula for UniformDisc

### Decision
Replace the rough approximation formula for calculating vibrational frequency in the UniformDisc class with the full, more accurate formula for the fundamental mode.

### Rationale
- Current implementation uses a simplified approximation with limited accuracy
- More accurate formula will provide better scientific results
- Proper physics formula will better represent real-world behavior of vibrating discs
- Maintain high precision standards across all calculations

### Implementation Details
1. Update the _calculate_properties method in UniformDisc class
2. Replace the current sqrt(G*m/(r*h^2)) approximation with the proper physics formula
3. Maintain Decimal precision in all calculations
4. Update comments to accurately reflect the formula being used


## 2025-03-25 10:25:45 - Inconsistency in OrbitalSystem Implementation

### Decision
Identified inconsistency between code comments and implementation in orbital_system.py: property 'gravity_at_max_radius' is referenced in print_properties() but marked as removed in code comments.

### Rationale
- Code comments on line 207 state "Removed gravity_at_max_radius property as requested"
- However, the print_properties method on line 286 still references this property
- This inconsistency could lead to KeyError exceptions during execution
- Code and comments should be aligned for maintainability

### Implementation Details
1. Code needs to be updated to either:
   a. Add back the calculation for gravity_at_max_radius property in _calculate_properties
   b. Remove the print statement for gravity_at_max_radius in print_properties
2. Fix should maintain the unconditional property display pattern established in previous decisions


[2025-03-25 15:03:30] - Decision: Add rfreq1 and rfreq2 properties to UniformOrbitalSystem

## Decision
Add two new optional properties to the UniformOrbitalSystem class: rfreq1 and rfreq2, representing the rotational frequencies of the central body and orbiting body respectively. Both properties will default to 0 when not specified.

## Rationale
This enhancement allows modeling the rotational properties of both bodies in an orbital system, which is important for accurate physics simulations. Adding these as optional parameters with defaults ensures backward compatibility.

## Implementation Details
See the orbital_system_rfreq_plan.md file for full implementation details. The plan includes updating the class initialization, adding property getters/setters, updating the print_properties method, fixing a bug with a non-existent property reference, and updating orbital_properties.py for testing.

4. Add CSV generation capabilities for all system types
5. Maintain high-precision calculations throughout the data generation process


[2025-03-25 15:48:55] - Improve Property Type Labeling in UniformOrbitalSystem

### Decision
Update the print_properties method in UniformOrbitalSystem to explicitly label frequency, period, and angular velocity with their types (i.e., "orbital").

### Rationale
- Improves clarity by explicitly identifying the property types in output display
- Helps users differentiate between orbital and rotational properties
- Maintains consistent labeling conventions across the system
- Reduces ambiguity in property interpretation

### Implementation Details
1. Modified print_properties method in UniformOrbitalSystem class
2. Changed "Frequency" to "Orbital Frequency"
3. Changed "Period" to "Orbital Period"
4. Changed "Angular Velocity" to "Orbital Angular Velocity"
5. Tested changes with orbital_properties.py to verify correct output formatting

[2025-03-26 11:22:30] - Add Calculated Rotational Properties to UniformOrbitalSystem

### Decision
Add six new calculated properties to the UniformOrbitalSystem class: Rperiod1, Rang1, Rvel1 for the first body, and Rperiod2, Rang2, Rvel2 for the second body.

### Rationale
- Provides more complete information about the rotational states of both bodies
- Allows users to see important rotational metrics without manual calculation
- Rotational period (inverse of frequency) is a more intuitive measure of rotation for many applications
- Angular velocity (rad/s) and equatorial velocity (m/s) are key parameters for analyzing rotational effects
- Consistent with the approach already implemented in UniformDisc class

### Implementation Details
1. Calculated rotational period (Rperiod1/2) as 1/frequency for non-zero frequencies (0 for non-rotating bodies)
2. Calculated angular velocity (Rang1/2) as 2π × frequency
3. Calculated equatorial velocity (Rvel1/2) as angular velocity × radius
4. Added appropriate display in print_properties with clear labels


## [2025-03-26 14:27:00] - Successfully Implemented Rotational Frequency Support

### Decision
Completed and committed the implementation of rotational frequency support in the UniformOrbitalSystem class, including all supporting documentation and fixes.

### Rationale
- Implementation follows the plan documented in orbital_system_rfreq_plan.md
- Successfully addressed the 'gravity_at_max_radius' property reference bug
- Ensures backward compatibility while adding new rotational capabilities
- Maintains consistent code style and documentation standards

### Implementation Details
1. Added optional rfreq1 and rfreq2 parameters to UniformOrbitalSystem constructor
2. Implemented property getters and setters following established patterns
3. Added rotational properties calculation in _calculate_properties
4. Removed the reference to non-existent 'gravity_at_max_radius' property
5. Updated memory bank with detailed implementation documentation
6. Successfully committed all changes to the repository


## [2025-03-26 14:54:20] - Improve Command-Line Argument Parsing

### Decision
Redesign the command-line argument parsing in orbital_properties.py, sphere_properties.py, and disc_properties.py to use a more robust approach that can handle all valid numeric formats, including scientific notation.

### Rationale
- Previous implementation used a restrictive regex pattern `r'(\w+)=([\d\.]+)'` that only accepted basic decimal numbers
- Scientific notation (e.g., 1e6) and other valid numeric formats were being rejected
- More robust parsing improves user experience by accepting all standard numeric notations
- Python's built-in float() conversion already handles these formats natively

### Implementation Details
1. Replaced regex-based numeric extraction with a simpler split-and-convert approach
2. Split arguments at the first equals sign to separate parameter names and values
3. Used Python's native float() conversion which handles all numeric formats including scientific notation
4. Added improved error handling with specific error messages for different failure modes
5. Maintained backward compatibility with existing command formats



## [2025-03-26 15:22:00] - Adopt Standard Argparse Module for Command-Line Interfaces

### Decision
Transition from custom argument parsing to Python's standard argparse module for all command-line interfaces in orbital_properties.py, sphere_properties.py, and disc_properties.py.

### Rationale
- Industry standard practice is to use argparse for CLI applications
- Argparse provides automatic help generation and type conversion
- Flag-based arguments (--param value) are more intuitive and widely used
- Better error handling and reporting for invalid inputs
- More maintainable and extensible code structure

### Implementation Details
1. Replaced custom parsing with argparse module in all three properties files
2. Converted param=value format to standard --param value flag format
3. Added proper type validation with argparse's type system
4. Set appropriate default values for optional parameters
5. Added automatic help text generation
6. Successfully tested with scientific notation values (e.g., 1e3, 5e0, 1e-1)
7. Updated documentation to reflect new command-line usage



## [2025-03-26 15:29:50] - Remove Unnecessary 0 to None Conversion in disc_properties.py

### Decision
Remove the code that converts a rotational frequency of 0 to None in disc_properties.py.

### Rationale
- A frequency of 0 Hz is a legitimate physical value representing a non-rotating disc
- The UniformDisc class already handles both 0 and None equivalently in calculations
- Unnecessary conversion adds complexity without serving any functional purpose
- Removing this special case handling improves code clarity

### Implementation Details
1. Removed the conditional statement that checks if rotational_freq is 0
2. Removed the line that converts 0 to None
3. Maintained the direct assignment of args.freq to rotational_freq
4. Successfully tested with disc_properties.py using a rotational frequency of 0



## [2025-03-26 18:54:00] - Enhance Memory Bank with Future Plans

### Decision
Update the Memory Bank with clearer future plans, including implementation of a complete test suite and visual plotting capabilities for generated data series.

### Rationale
- Provides a roadmap for future development
- Ensures test coverage is prioritized for robustness
- Visual data representation will make analysis more accessible
- Documents the development trajectory for all team members

### Implementation Details
1. Added planned tasks to progress.md
2. Updated memory bank files to reflect recent command-line interface improvements
3. Maintained consistent documentation formatting across all files
4. Used timestamps to track when updates were made


## [2025-03-26 18:57:00] - Fix gravity_at_max_radius Reference in UniformDisc

### Decision
Remove the reference to the non-existent property 'gravity_at_max_radius' in the print_properties method of the UniformDisc class.

### Rationale
- Code comments on line 173 indicate that the 'gravity_at_max_radius' property was removed
- However, the print_properties method on line 216 still referenced this property
- This inconsistency could lead to KeyError exceptions during execution
- Fix aligns with similar bug fix previously applied to the UniformOrbitalSystem class
- Maintains consistency between code comments and implementation

### Implementation Details
1. Removed the line that prints 'Gravity At Max Radius' from the print_properties method
2. No change to the _calculate_properties method was needed as the property was already removed
3. Tested with disc_properties.py to ensure consistent output
4. Fixed maintains the unconditional property display pattern established previously

5. Tested implementation with various combinations of rotational frequencies

[2025-03-28 15:24:31] - Optimized plots in inertia_frequency_comparison.py

Decision: Combine rotational and harmonic frequency plots into a single plot for better comparison, and remove individual system plots to streamline output.

Rationale: This change improves data visualization by allowing direct comparison between rotational and harmonic frequencies across all systems in a single view. It also reduces output clutter by removing redundant individual system plots.

Implications: More efficient visualization of frequency relationships across different physical systems. The script now generates only two plots: the combined frequencies plot and the surface velocity plot.

## [2025-03-29 05:48:00] - Repository Maintenance - Remove Embedded Repository

### Decision
Removed an accidentally added embedded git repository (RooFlow) from the main repository index.

### Rationale
- Embedded git repositories cause issues with cloning the outer repository
- Git's warning indicated this was not the intended behavior
- Proper submodule usage requires explicit submodule commands
- Keeping the directory while removing it from git index maintains local access to files

### Implementation Details
1. Identified embedded repository warning after running git status
2. Initially committed all changes to the repository
3. Used git rm --cached RooFlow to remove the directory from git index
4. Created a follow-up commit to properly document the removal
5. Files remain available locally but won't be tracked in git


## [2025-04-01 03:55:00] - Create Separate Data Preparation and Plotting Scripts

### Decision
Separate the data generation and plotting functionality of inertia_frequency_comparison.py into two separate scripts: inertia_frequency_comparison_dataprep.py for data generation and inertia_frequency_plotter.py for visualization.

### Rationale
- Separating concerns improves modularity and maintainability
- Pre-generated data can be reused for different visualization approaches
- CSV files provide a standard interchange format between scripts
- Allows for visualization without recalculating physical properties
- Enables easier comparison of different plotting methods

### Implementation Details
1. Created inertia_frequency_comparison_dataprep.py to generate and export data to CSV files
2. Developed inertia_frequency_plotter.py to read CSV files and create identical plots to the original script
3. Maintained logarithmic scaling in the plots to properly visualize values spanning many orders of magnitude
4. Preserved the same visual style, markers, colors, and annotations as the original plots
5. Added command-line argument support for flexible file path specification



## [2025-04-01 07:16:00] - Create Specialized Orbital System Scripts

### Decision
Create dedicated scripts for modeling and analyzing specific orbital systems: orbital_inertia_frequency_dataprep.py for generating data about cosmic and quantum scale orbital systems, and orbital_inertia_frequency_plotter.py for visualizing this data.

### Rationale
- Different orbital systems (cosmic and quantum) require specific parameterization that would clutter the general-purpose implementation
- Specialized scripts allow for precise modeling of specific physical scenarios
- Separation of cosmic (Sun-Earth) and quantum (Hydrogen atom) systems makes comparisons across scales more manageable
- Including Schwarzschild radius reference points enables exploration of relativistic effects
- Maintaining the same data structure and visualization format ensures consistency across the physics modeling system

### Implementation Details
1. Created orbital_inertia_frequency_dataprep.py to model two specific orbital systems:
   - Cosmic System (Sun-Earth): Using actual physical parameters for Sun and Earth
   - Quantum System (Hydrogen atom): Using actual physical parameters for proton and electron
2. Implemented variants for each system at different orbital radii relative to Schwarzschild radius:
   - Cosmic: Low (4/3 Rs), Reference (Earth's actual orbit), High (4e5 Rs)
   - Quantum: Low (Bohr radius), Medium (4e5 Rs), High (4e10 Rs)
3. Developed orbital_inertia_frequency_plotter.py to create visualizations identical in style to inertia_frequency_plotter.py
4. Maintained consistent data structures and CSV export/import format for compatibility
5. Preserved logarithmic scaling to visualize the extreme ranges of values across these systems

[2025-04-01 08:55:08] - Added 'orbital_frequency' property to orbital_system.py for clarity, mirroring 'rotational_frequency'.

