# Data Series Generation Prototype Implementation

This document outlines a prototype implementation for the data series generation and CSV output functionality. It includes pseudocode and examples to guide the development process.

## 1. BasePhysicalSystem Class Extensions

The core functionality will be implemented in the BasePhysicalSystem class, which all system types inherit from:

```python
# Pseudocode for BasePhysicalSystem extensions

class BasePhysicalSystem:
    # Existing code...
    
    def __init__(self):
        """Initialize the base physical system."""
        self._properties = {}
        self._input_params = {}
        self._dataset_config = None
        self._series_data = None
    
    def configure_dataset(self, param_name, start_value, end_value, other_props=None):
        """
        Configure the dataset parameters for generating a data series.
        
        Args:
            param_name (str): Name of the parameter to vary
            start_value: Starting value for the parameter range
            end_value: Ending value for the parameter range
            other_props (list, optional): List of other property names to include in the dataset
        """
        # Validate parameter name exists
        if param_name not in self._input_params and not hasattr(self, param_name):
            raise ValueError(f"Parameter '{param_name}' does not exist in this system")
        
        # Validate start < end
        start_decimal = self._to_decimal(start_value)
        end_decimal = self._to_decimal(end_value)
        if start_decimal >= end_decimal:
            raise ValueError(f"Start value ({start_value}) must be less than end value ({end_value})")
        
        # Store configuration
        self._dataset_config = {
            'type': 'single',
            'param': param_name,
            'start': start_decimal,
            'end': end_decimal,
            'other_props': other_props or []
        }
        
        # Reset any existing data
        self._series_data = None
    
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
        # Validate parameters exist
        for param in [param1, param2]:
            if param not in self._input_params and not hasattr(self, param):
                raise ValueError(f"Parameter '{param}' does not exist in this system")
        
        # Validate ranges
        start1_decimal = self._to_decimal(start1)
        end1_decimal = self._to_decimal(end1)
        start2_decimal = self._to_decimal(start2)
        end2_decimal = self._to_decimal(end2)
        
        if start1_decimal >= end1_decimal:
            raise ValueError(f"Start value for {param1} ({start1}) must be less than end value ({end1})")
        if start2_decimal >= end2_decimal:
            raise ValueError(f"Start value for {param2} ({start2}) must be less than end value ({end2})")
        
        # Store configuration
        self._dataset_config = {
            'type': 'dual',
            'param1': param1,
            'start1': start1_decimal,
            'end1': end1_decimal,
            'param2': param2,
            'start2': start2_decimal,
            'end2': end2_decimal,
            'other_props': other_props or []
        }
        
        # Reset any existing data
        self._series_data = None
    
    def generate_series(self, intervals):
        """
        Generate a data series by varying the configured parameter.
        
        Args:
            intervals (int): Number of intervals to generate data for
            
        Returns:
            list: List of data points
        """
        if not self._dataset_config:
            raise ValueError("Dataset not configured. Call configure_dataset() first.")
        
        if intervals <= 0:
            raise ValueError("Number of intervals must be positive")
        
        if self._dataset_config['type'] == 'single':
            return self._generate_single_param_series(intervals)
        else:
            raise ValueError("For dual parameter datasets, use generate_series_3d()")
    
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
        if not self._dataset_config or self._dataset_config['type'] != 'dual':
            raise ValueError("Dual dataset not configured. Call configure_dual_dataset() first.")
        
        if intervals_x <= 0 or intervals_y <= 0:
            raise ValueError("Number of intervals must be positive")
        
        return self._generate_dual_param_series(intervals_x, intervals_y)
    
    def _generate_single_param_series(self, intervals):
        """Generate data series for a single parameter variation."""
        config = self._dataset_config
        param_name = config['param']
        start_value = config['start']
        end_value = config['end']
        other_props = config['other_props']
        
        # Calculate step size
        from decimal import Decimal
        step = (end_value - start_value) / Decimal(intervals)
        
        # Store original parameter value
        original_value = None
        if hasattr(self, param_name):
            original_value = getattr(self, param_name)
        
        # Generate data points
        data_points = []
        
        for i in range(intervals + 1):
            # Calculate parameter value for this step
            param_value = start_value + step * Decimal(i)
            
            # Set parameter value
            if hasattr(self, param_name):
                setattr(self, param_name, param_value)
            
            # Recalculate properties
            self._calculate_properties()
            
            # Create data point
            data_point = {param_name: self._format_output(param_value)}
            
            # Add requested properties
            for prop in other_props:
                if prop in self._properties:
                    data_point[prop] = self._format_output(self._properties[prop])
            
            data_points.append(data_point)
        
        # Restore original parameter value if needed
        if original_value is not None:
            setattr(self, param_name, original_value)
            self._calculate_properties()
        
        # Store generated data
        self._series_data = data_points
        
        return data_points
    
    def _generate_dual_param_series(self, intervals_x, intervals_y):
        """Generate data series for a dual parameter variation."""
        config = self._dataset_config
        param1 = config['param1']
        start1 = config['start1']
        end1 = config['end1']
        param2 = config['param2']
        start2 = config['start2']
        end2 = config['end2']
        other_props = config['other_props']
        
        # Calculate step sizes
        from decimal import Decimal
        step1 = (end1 - start1) / Decimal(intervals_x)
        step2 = (end2 - start2) / Decimal(intervals_y)
        
        # Store original parameter values
        original_value1 = None
        original_value2 = None
        if hasattr(self, param1):
            original_value1 = getattr(self, param1)
        if hasattr(self, param2):
            original_value2 = getattr(self, param2)
        
        # Generate data points
        data_points = []
        
        for i in range(intervals_x + 1):
            param1_value = start1 + step1 * Decimal(i)
            
            for j in range(intervals_y + 1):
                param2_value = start2 + step2 * Decimal(j)
                
                # Set parameter values
                if hasattr(self, param1):
                    setattr(self, param1, param1_value)
                if hasattr(self, param2):
                    setattr(self, param2, param2_value)
                
                # Recalculate properties
                self._calculate_properties()
                
                # Create data point
                data_point = {
                    param1: self._format_output(param1_value),
                    param2: self._format_output(param2_value)
                }
                
                # Add requested properties
                for prop in other_props:
                    if prop in self._properties:
                        data_point[prop] = self._format_output(self._properties[prop])
                
                data_points.append(data_point)
        
        # Restore original parameter values if needed
        if original_value1 is not None:
            setattr(self, param1, original_value1)
        if original_value2 is not None:
            setattr(self, param2, original_value2)
        self._calculate_properties()
        
        # Store generated data
        self._series_data = data_points
        
        return data_points
    
    def to_csv(self, filename, data=None):
        """
        Export data to CSV.
        
        Args:
            filename (str): Output file path
            data (list, optional): Data to export. If None, uses the last generated series.
        """
        import csv
        
        # Use provided data or last generated data
        export_data = data or self._series_data
        
        if not export_data:
            raise ValueError("No data to export. Generate data first.")
        
        # Determine headers from first data point
        headers = list(export_data[0].keys())
        
        # Write to CSV
        with open(filename, 'w', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=headers)
            writer.writeheader()
            writer.writerows(export_data)
        
        return True
    
    def print_properties(self, exclude_output=False):
        """
        Print all properties of the system in a formatted way.
        
        Args:
            exclude_output (bool): If True, does not print output
            
        Returns:
            dict: Dictionary of formatted properties
        """
        formatted_properties = {}
        
        # Format input parameters
        if self._input_params:
            for key, value in self._input_params.items():
                formatted_key = key.replace('_', ' ').title()
                formatted_properties[formatted_key] = value
        
        # Format calculated properties
        for key, value in self._properties.items():
            formatted_key = key.replace('_', ' ').title()
            formatted_properties[formatted_key] = self._format_output(value)
        
        # Print if not excluded
        if not exclude_output:
            # Print input parameters
            print(f"\n{self.__class__.__name__} Input Parameters:")
            print("=" * 40)
            for key, value in self._input_params.items():
                formatted_key = key.replace('_', ' ').title()
                print(f"{formatted_key}: {value}")
            
            # Print calculated properties
            print(f"\n{self.__class__.__name__} Calculated Properties:")
            print("=" * 40)
            for key, value in self.get_properties().items():
                formatted_key = key.replace('_', ' ').title()
                print(f"{formatted_key}: {value}")
            print("=" * 40)
        
        return formatted_properties
```

## 2. Example Usage

### Single Parameter Variation Example

```python
# Example usage for UniformSphere
from uniform_sphere import UniformSphere

# Initialize the system
sphere = UniformSphere(radius="6.37e6", mass="5.97e24", rotational_frequency="1.16e-5")

# Configure dataset to vary radius
sphere.configure_dataset(
    param_name="radius",
    start_value="6.0e6",
    end_value="7.0e6",
    other_props=["volume", "surface_gravity", "escape_velocity"]
)

# Generate data series with 10 intervals
data = sphere.generate_series(intervals=10)

# Print first few data points
print("Data Series for Varying Radius:")
for i, point in enumerate(data[:3]):
    print(f"Point {i+1}:")
    for key, value in point.items():
        print(f"  {key}: {value}")
    print()

# Export to CSV
sphere.to_csv("sphere_radius_variation.csv")
print(f"Data exported to sphere_radius_variation.csv")
```

### Dual Parameter Variation Example

```python
# Example usage for UniformOrbitalSystem
from orbital_system import UniformOrbitalSystem

# Initialize the system
orbital = UniformOrbitalSystem(
    m1="5.97e24",    # Earth mass (kg)
    m2="7.34e22",    # Moon mass (kg)
    r1="6.37e6",     # Earth radius (m)
    r2="1.74e6",     # Moon radius (m)
    r_o="3.84e8"     # Earth-Moon distance (m)
)

# Configure dual dataset to vary masses and orbital distance
orbital.configure_dual_dataset(
    param1="m1", start1="5.0e24", end1="6.0e24",
    param2="r_o", start2="3.5e8", end2="4.0e8",
    other_props=["total_mass", "reduced_mass", "orbital_period", "total_energy"]
)

# Generate 3D data series with 5x5 grid
data = orbital.generate_series_3d(intervals_x=5, intervals_y=5)

# Print summary information
print(f"Generated {len(data)} data points in a grid")
print(f"Parameter 1 (m1) range: {data[0]['m1']} to {data[-1]['m1']}")
print(f"Parameter 2 (r_o) range: {data[0]['r_o']} to {data[-1]['r_o']}")

# Export to CSV
orbital.to_csv("orbital_parameter_study.csv")
print(f"Data exported to orbital_parameter_study.csv")
```

## 3. Implementation Guidance

### Key Considerations

1. **Decimal Precision**: All calculations should maintain high precision using the Decimal type.
2. **Parameter Independence**: The system should correctly restore original parameter values after generating data.
3. **Error Handling**: Validate all inputs and provide clear error messages.
4. **CSV Formatting**: Ensure consistent formatting in CSV output.
5. **Memory Efficiency**: For large datasets, consider generating data points one at a time to reduce memory usage.

### Implementation Steps

1. Extend the BasePhysicalSystem class with dataset configuration methods
2. Implement the single parameter variation functionality
3. Implement the dual parameter variation functionality
4. Add CSV export capability
5. Update all system classes to ensure their _calculate_properties() method works with parameter variations
6. Add comprehensive tests using the test plan

### Potential Challenges

1. **Recalculation Overhead**: For complex systems, recalculating all properties for each data point may be computationally expensive.
2. **Precision Maintenance**: Ensure floating-point precision issues don't affect the results, especially at extreme parameter values.
3. **Error Propagation**: Implement proper error handling for invalid inputs or calculations.
4. **Memory Management**: Large datasets with many parameters could consume significant memory.

## 4. Future Extensions

1. Support for three or more parameter variations
2. Built-in data visualization capabilities
3. Incremental data generation for very large parameter spaces
4. Additional export formats (JSON, Excel, HDF5)
5. Integration with data analysis libraries like pandas