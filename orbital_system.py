"""
Uniform Orbital System module.

This module provides the UniformOrbitalSystem class for modeling
orbital systems according to Newtonian physics.
"""

from decimal import Decimal
import math
from base_system import BasePhysicalSystem
import constants
import utils

class UniformOrbitalSystem(BasePhysicalSystem):
    """
    Class representing a uniform orbital system with two masses.
    
    This class models orbital systems following Newtonian physics
    and Keplerian laws of planetary motion.
    """
    
    def __init__(self, m1, m2, r1, r2, r_o, name=None):
        """
        Initialize a uniform orbital system.
        
        Args:
            m1: Mass of first body (kg)
            m2: Mass of second body (kg)
            r1: Radius of first body (m)
            r2: Radius of second body (m)
            r_o: Orbital radius - distance between centers of mass (m)
            name: Optional name for the orbital system
        """
        super().__init__()
        
        # Set default name based on class description
        if name is not None:
            self.name = name
        else:
            self.name = "Uniform Orbital System"
        
        # Store input parameters
        self._store_input_param('m1', m1)
        self._store_input_param('m2', m2)
        self._store_input_param('r1', r1)
        self._store_input_param('r2', r2)
        self._store_input_param('r_o', r_o)
        
        # Convert all inputs to Decimal and store as private attributes
        self._m1 = self._to_decimal(m1)
        self._m2 = self._to_decimal(m2)
        self._r1 = self._to_decimal(r1)
        self._r2 = self._to_decimal(r2)
        self._r_o = self._to_decimal(r_o)
        
        # Calculate and store system properties
        self._calculate_properties()
    
    # Property getters and setters
    @property
    def m1(self):
        """Get the mass of first body."""
        return self._m1
        
    @m1.setter
    def m1(self, value):
        """Set the mass of first body and recalculate properties."""
        self._m1 = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def m2(self):
        """Get the mass of second body."""
        return self._m2
        
    @m2.setter
    def m2(self, value):
        """Set the mass of second body and recalculate properties."""
        self._m2 = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def r1(self):
        """Get the radius of first body."""
        return self._r1
        
    @r1.setter
    def r1(self, value):
        """Set the radius of first body and recalculate properties."""
        self._r1 = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def r2(self):
        """Get the radius of second body."""
        return self._r2
        
    @r2.setter
    def r2(self, value):
        """Set the radius of second body and recalculate properties."""
        self._r2 = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def r_o(self):
        """Get the orbital radius."""
        return self._r_o
        
    @r_o.setter
    def r_o(self, value):
        """Set the orbital radius and recalculate properties."""
        self._r_o = self._to_decimal(value)
        self._calculate_properties()
    
    def _calculate_properties(self):
        """Calculate all properties of the orbital system."""
        # Total mass of the system
        self._properties['total_mass'] = self.m1 + self.m2
        
        # Surface area approximation (sum of areas of both bodies)
        self._properties['surface_area'] = (
            Decimal('4') * constants.PI * (self.r1**2 + self.r2**2)
        )
        
        # Volume approximation (sum of volumes of both bodies)
        self._properties['volume'] = (
            Decimal('4') / Decimal('3') * constants.PI * (self.r1**3 + self.r2**3)
        )
        
        # Moment of inertia about axis of least resistance
        # For an orbital system, this is perpendicular to the orbital plane through the barycenter
        # I = μ * r_o² + I₁ + I₂
        # Where μ is reduced mass, r_o is orbital radius, I₁ and I₂ are moments of inertia of the bodies
        
        # Calculate individual body moments (assuming spherical bodies)
        body1_moment = Decimal('2') / Decimal('5') * self.m1 * self.r1**2
        body2_moment = Decimal('2') / Decimal('5') * self.m2 * self.r2**2
        
        # Calculate distances from barycenter
        r1_barycenter = self.m2 * self.r_o / (self.m1 + self.m2)
        r2_barycenter = self.m1 * self.r_o / (self.m1 + self.m2)
        
        # Apply parallel axis theorem for each body: I = I_cm + m*d²
        body1_orbital_moment = body1_moment + self.m1 * r1_barycenter**2
        body2_orbital_moment = body2_moment + self.m2 * r2_barycenter**2
        
        # Total moment of inertia is the sum
        self._properties['moment_of_inertia'] = body1_orbital_moment + body2_orbital_moment
        
        # Removed gravitational_force property as requested
        
        # Reduced mass (μ = m1*m2/(m1+m2))
        self._properties['reduced_mass'] = (
            self.m1 * self.m2 / (self.m1 + self.m2)
        )
        
        # Gravitational potential energy (U = -G*m1*m2/r)
        self._properties['potential_energy'] = (
            -constants.G * self.m1 * self.m2 / self.r_o
        )
        
        # Calculate orbital period using Kepler's third law
        # T^2 = (4*π^2*r^3)/(G*(m1+m2))
        period_squared = (
            Decimal('4') * constants.PI * constants.PI * self.r_o**3 /
            (constants.G * (self.m1 + self.m2))
        )
        self._properties['orbital_period'] = period_squared.sqrt()
        self._properties['period'] = self._properties['orbital_period']
        
        # Orbital frequency (f = 1/T)
        self._properties['rotational_frequency'] = Decimal('1') / self._properties['orbital_period']
        
        # Angular velocity (ω = 2π/T)
        self._properties['angular_velocity'] = (
            Decimal('2') * constants.PI / self._properties['orbital_period']
        )
        
        # Orbital velocity for circular orbit
        # v = sqrt(G*(m1+m2)/r)
        self._properties['orbital_velocity'] = (
            (constants.G * (self.m1 + self.m2) / self.r_o).sqrt()
        )
        
        # Removed moment_of_inertia property as requested
        
        # Kinetic energy of orbital motion
        # K = 1/2 * μ * v^2
        self._properties['kinetic_energy'] = (
            Decimal('0.5') * self._properties['reduced_mass'] *
            self._properties['orbital_velocity']**2
        )
        
        # Angular momentum (L = μ*r*v)
        self._properties['angular_momentum'] = (
            self._properties['reduced_mass'] * self.r_o * self._properties['orbital_velocity']
        )
        
        # Escape velocity from the system
        # v_esc = sqrt(2*G*(m1+m2)/r)
        self._properties['escape_velocity'] = (
            (Decimal('2') * constants.G * (self.m1 + self.m2) / self.r_o).sqrt()
        )
        
        # Removed surface gravity properties as requested
        
        # Removed gravity_at_max_radius property as requested
        
        # Barycenter (center of mass) distance from m1
        # r_b1 = (m2*r_o)/(m1+m2)
        self._properties['barycenter_distance_from_body1'] = (
            self.m2 * self.r_o / (self.m1 + self.m2)
        )
        
        # For a circular orbit in a 2-body system, we can either:
        # 1. Add KE and PE: E = KE + PE = 0.5*μ*v² - G*m1*m2/r
        # 2. Use the virial theorem: E = -K = -PE/2 = -G*m1*m2/(2*r)
        
        # Method 1: Direct sum of energies
        potential = self._properties['potential_energy']
        kinetic = self._properties['kinetic_energy']
        total_energy_sum = potential + kinetic
        
        # Method 2: Virial theorem (should equal method 1 for circular orbits)
        virial_energy = -constants.G * self.m1 * self.m2 / (Decimal('2') * self.r_o)
        
        # Set total energy using virial theorem (more numerically stable)
        self._properties['total_energy'] = virial_energy
        
        # Verify energy calculation consistency
        energy_diff = abs(total_energy_sum - virial_energy)
        if energy_diff > Decimal('1e-10') * abs(virial_energy):
            print(f"WARNING: Orbital energy calculation discrepancy: direct sum={total_energy_sum}, virial={virial_energy}")
        
        # System density approximation
        system_volume = self._properties['volume']
        if system_volume > Decimal('0'):
            self._properties['density'] = self._properties['total_mass'] / system_volume
        
        # Add relativistic properties
        # Schwarzschild radius for combined mass
        self._properties['schwarzschild_radius'] = (
            Decimal('2') * constants.G * self._properties['total_mass'] /
            (constants.SPEED_OF_LIGHT ** 2)
        )
        
        # Gravitational time dilation at orbital distance
        time_dilation_term = Decimal('2') * constants.G * self._properties['total_mass'] / (self.r_o * constants.SPEED_OF_LIGHT ** 2)
        
        # For precision, avoid subtraction from 1 when the term is very small
        if time_dilation_term < Decimal('1e-15'):
            # Use approximation 1 - x/2 for sqrt(1-x) when x is very small
            self._properties['gravitational_time_dilation'] = Decimal('1') - (time_dilation_term / Decimal('2'))
        else:
            time_dilation_factor = Decimal('1') - time_dilation_term
            # Ensure we don't try to take square root of negative number
            if time_dilation_factor > Decimal('0'):
                self._properties['gravitational_time_dilation'] = time_dilation_factor.sqrt()
            else:
                # System is inside its own Schwarzschild radius
                self._properties['gravitational_time_dilation'] = Decimal('0')
        
        # Vibrational frequency approximation
        # Using orbital frequency as a proxy for the system's "vibration"
        self._properties['vibrational_frequency'] = self._properties['rotational_frequency']
        
    def print_properties(self):
        """Print the properties of the orbital system."""
        # Print the name first
        print(f"Name: {self.name}")
        
        # Print input properties with no headers
        print(f"M1: {self._format_output(self._to_decimal(self._input_params.get('m1', '0')))} kg")
        print(f"M2: {self._format_output(self._to_decimal(self._input_params.get('m2', '0')))} kg")
        print(f"R1: {self._format_output(self._to_decimal(self._input_params.get('r1', '0')))} m")
        print(f"R2: {self._format_output(self._to_decimal(self._input_params.get('r2', '0')))} m")
        print(f"R_o: {self._format_output(self._to_decimal(self._input_params.get('r_o', '0')))} m")
        
        # Basic properties
        if 'total_mass' in self._properties:
            print(f"Total Mass: {self._format_output(self._properties['total_mass'])} kg")
        if 'surface_area' in self._properties:
            print(f"Surface Area: {self._format_output(self._properties['surface_area'])} m²")
        if 'volume' in self._properties:
            print(f"Volume: {self._format_output(self._properties['volume'])} m³")
        if 'moment_of_inertia' in self._properties:
            print(f"Moment Of Inertia: {self._format_output(self._properties['moment_of_inertia'])} kg·m²")
        if 'density' in self._properties:
            print(f"Density: {self._format_output(self._properties['density'])} kg/m³")
        
        # Motion properties
        if 'rotational_frequency' in self._properties:
            print(f"Frequency: {self._format_output(self._properties['rotational_frequency'])} Hz")
        if 'period' in self._properties:
            print(f"Period: {self._format_output(self._properties['period'])} s")
        if 'angular_velocity' in self._properties:
            print(f"Angular Velocity: {self._format_output(self._properties['angular_velocity'])} rad/s")
        
        # Gravitational properties
        if 'schwarzschild_radius' in self._properties:
            print(f"Schwarzschild Radius: {self._format_output(self._properties['schwarzschild_radius'])} m")
        if 'gravitational_time_dilation' in self._properties:
            time_dilation = self._properties['gravitational_time_dilation']
            print(f"Gravitational Time Dilation: {time_dilation:.50e} (dimensionless)")
        if 'gravity_at_max_radius' in self._properties:
            print(f"Gravity At Max Radius: {self._format_output(self._properties['gravity_at_max_radius'])} m/s²")
        
        # Energy properties - always show in this order
        if 'potential_energy' in self._properties:
            print(f"Total Potential Energy: {self._format_output(self._properties['potential_energy'])} J")
        if 'kinetic_energy' in self._properties:
            print(f"Total Kinetic Energy: {self._format_output(self._properties['kinetic_energy'])} J")
        if 'total_energy' in self._properties:
            print(f"Total Energy: {self._format_output(self._properties['total_energy'])} J")
        
        # Harmonic properties
        if 'vibrational_frequency' in self._properties:
            print(f"Vibrational Frequency: {self._format_output(self._properties['vibrational_frequency'])} Hz")