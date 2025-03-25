# UniformDisc Rotation Property Specification

## Overview
This document outlines the architectural changes needed for the UniformDisc class to always calculate and display rotational properties, including a new tangential velocity property.

## Required Changes

### _calculate_properties Method

1. **Modify conditional calculations:**
   - Replace the current conditional block (lines 126-146) to always calculate rotational properties
   - Use Decimal('0') as the default value for rotational frequency when none is provided
   - Store and preserve the actual rfreq value (which could be None)

2. **Add tangential velocity calculation:**
   - Calculate tangential velocity as (v = r × ω) at the disc's edge
   - Add a clear comment for the calculation
   - Handle zero angular velocity gracefully

### print_properties Method

1. **Update display logic:**
   - Always display all rotational properties regardless of values
   - Ensure consistent naming (use "Rotational" prefix for clarity)
   - Display in consistent order:
     - Rotational Frequency
     - Rotational Period
     - Rotational Angular Velocity
     - Rotational Tangential Velocity

2. **Format standardization:**
   - Use _format_output for all values
   - Include proper units (Hz, s, rad/s, m/s)
   - Maintain scientific notation formatting

## Implementation Guidelines

- Use descriptive property names with "rotational_" prefix in internal dictionaries
- Maintain all existing functionality for other properties
- Ensure zero/None checks are performed for all calculations to avoid errors
- Preserve existing precision and formatting standards

## Testing Requirements

The updated class should:
- Display all rotational properties when frequency is 0 or None
- Calculate correct tangential velocity (v = r × ω)
- Maintain backward compatibility with existing code