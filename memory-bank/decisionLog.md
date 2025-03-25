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
4. Add CSV generation capabilities for all system types
5. Maintain high-precision calculations throughout the data generation process