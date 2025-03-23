# System Properties Data Series Generator - Release Specification

## Overview
This document specifies the implementation details for extending the System Properties library with data series generation and CSV output capabilities. This feature will allow users to analyze how system properties change across parameter ranges.

## 1. Feature Requirements

### 1.1 Core Requirements
- Remove default console printing in favor of configurable output methods
- Allow configuration of data series based on varying one or two parameters
- Support generation of data across specified parameter ranges with configurable intervals
- Provide CSV output functionality for all generated data series
- Maintain high-precision calculations throughout the data generation process

### 1.2 User Workflow
1. Instantiate a physical system object with initial parameters
2. Configure one or more parameters to vary across specified ranges
3. Generate data series with desired intervals
4. Export results to CSV format

## 2. Architecture Changes

### 2.1 BasePhysicalSystem Class Extensions

#### New Methods
```python
def configure_dataset(self, param_name, start_value, end_value, other_props=None):
    """
    Configure the dataset parameters for generating a data series.
    
    Args:
        param_name (str): Name of the parameter to vary
        start_value: Starting value for the parameter range
        end_value: Ending value for the parameter range
        other_props (list, optional): List of other property names to include in the dataset
    """
    
def generate_series(self, intervals):
    """
    Generate a data series by varying the configured parameter.
    
    Args:
        intervals (int): Number of intervals to generate data for
        
    Returns:
        list: List of data points
    """
    
def to_csv(self, filename, data=None):
    """
    Export data to CSV.
    
    Args:
        filename (str): Output file path
        data (list, optional): Data to export. If None, uses the last generated series.
    """
```

#### Modified Methods
```python
def print_properties(self, exclude_output=False):
    """
    Print all properties of the system in a formatted way.
    
    Args:
        exclude_output (bool): If True, does not print output
        
    Returns:
        dict: Dictionary of formatted properties
    """
```

### 2.2 Data Series Configuration
The system will support two types of data series:
1. Single-parameter variation
2. Dual-parameter variation (matrix/grid of results)

```python
def configure_dual_dataset(self, param1, start1, end1, param2, start2, end2, other_props=None):
    """
    Configure the dataset for varying two parameters.
    
    Args:
        param1 (str): First parameter name to vary
        start1: Starting value for first parameter
        end1: Ending value for first parameter
        param2 (str): Second parameter name to vary
        start2: Starting value for second parameter
        end2: Ending value for second parameter
        other_props (list, optional): List of other property names to include
    """
    
def generate_series_3d(self, intervals_x, intervals_y, intervals_z=0):
    """
    Generate a 3D data series by varying two parameters.
    
    Args:
        intervals_x (int): Number of intervals for first parameter
        intervals_y (int): Number of intervals for second parameter
        intervals_z (int, optional): Number of intervals for third parameter if needed
        
    Returns:
        list: List of data points
    """
```

## 3. Implementation Details

### 3.1 Data Series Generation
- Parameter values should be evenly distributed across the specified range
- Each data point should include all configured properties
- Calculations should maintain high precision throughout
- Property values should be stored in original Decimal form and only formatted when writing to CSV

### 3.2 CSV Output
- First row should contain headers (parameter names and property names)
- All numerical values should be formatted in scientific notation with 8 digits of precision
- Include metadata row with system information (optional)

### 3.3 Error Handling
- Validate parameter names exist in system
- Check that start and end values are valid (start < end)
- Ensure intervals value is positive

## 4. Example Usage

```python
# Example 1: Single parameter variation
sphere = UniformSphere(radius="6.37e6", mass="5.97e24")
sphere.configure_dataset(param_name="radius", 
                        start_value="6.0e6", 
                        end_value="7.0e6",
                        other_props=["volume", "surface_gravity", "escape_velocity"])
data = sphere.generate_series(intervals=10)
sphere.to_csv("radius_variation.csv")

# Example 2: Dual parameter variation
orbital = UniformOrbitalSystem(m1="5.97e24", m2="7.34e22", r1="6.37e6", r2="1.74e6", r_o="3.84e8")
orbital.configure_dual_dataset(
    param1="m1", start1="5.0e24", end1="6.0e24",
    param2="r_o", start2="3.0e8", end2="4.0e8",
    other_props=["total_mass", "reduced_mass", "orbital_period"]
)
data = orbital.generate_series_3d(intervals_x=5, intervals_y=5)
orbital.to_csv("mass_distance_variation.csv")
```

## 5. Migration Strategy

### 5.1 Backward Compatibility
- Maintain existing class interfaces
- Make default output optional but enabled by default
- Document changes thoroughly for users

### 5.2 Testing Strategy
- Create test cases for all new methods
- Verify high precision is maintained through the data series generation
- Validate CSV output format
- Test with extreme parameter ranges

## 6. Implementation Timeline
1. Base architecture changes
2. Single parameter variation
3. Dual parameter variation
4. CSV output functionality
5. Documentation and examples

## 7. Future Extensions
- Support for 3+ parameter variations
- Integration with plotting libraries
- Additional export formats (JSON, Excel)
- Parameter sweep optimization