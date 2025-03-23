"""
Base class for physical systems.

This module provides a base class with common functionality for
all physical system implementations.
"""

from decimal import Decimal
import utils
import constants

class BasePhysicalSystem:
    """
    Base class for physical systems.
    
    This class provides common functionality for converting values to Decimal,
    formatting output, and defining the interface for all physical systems.
    """
    
    def __init__(self):
        """Initialize the base physical system."""
        self._properties = {}
        self._input_params = {}
    
    def _to_decimal(self, value):
        """
        Convert a value to Decimal.
        
        Args:
            value: Value to convert
            
        Returns:
            Decimal: Decimal representation of the value
        """
        return utils.to_decimal(value)
    
    def _format_output(self, value):
        """
        Format a value for output in scientific notation with 8 digits past decimal.
        
        Args:
            value: Value to format
            
        Returns:
            str: Formatted value in scientific notation
        """
        return utils.format_scientific(value)
    
    def _store_input_param(self, name, value):
        """Store an input parameter with its original value."""
        if value is not None:
            self._input_params[name] = str(value)
    
    def get_properties(self):
        """
        Get all properties of the system as a dictionary.
        
        Returns:
            dict: Dictionary of property names and their formatted values
        """
        formatted_properties = {}
        for key, value in self._properties.items():
            formatted_properties[key] = self._format_output(value)
        
        return formatted_properties
    
    def print_properties(self):
        """Print all properties of the system in a formatted way."""
        # Print input parameters
        if self._input_params:
            print(f"\n{self.__class__.__name__} Input Parameters:")
            print("=" * 40)
            for key, value in self._input_params.items():
                # Format the parameter name with spaces instead of underscores
                formatted_key = key.replace('_', ' ').title()
                print(f"{formatted_key}: {value}")
        
        # Print calculated properties
        properties = self.get_properties()
        
        print(f"\n{self.__class__.__name__} Calculated Properties:")
        print("=" * 40)
        for key, value in properties.items():
            # Format the property name with spaces instead of underscores
            formatted_key = key.replace('_', ' ').title()
            print(f"{formatted_key}: {value}")
        print("=" * 40)