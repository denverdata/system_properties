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
    
    def __init__(self, m1, m2, r1, r2, r_o, rfreq1=0, rfreq2=0, name=None):
        """
        Initialize a uniform orbital system.
        
        Args:
            m1: Mass of first body (kg)
            m2: Mass of second body (kg)
            r1: Radius of first body (m)
            r2: Radius of second body (m)
            r_o: Orbital radius - distance between centers of mass (m)
            rfreq1: Optional rotational frequency of first body (Hz), defaults to 0
            rfreq2: Optional rotational frequency of second body (Hz), defaults to 0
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
        self._store_input_param('rfreq1', rfreq1)
        self._store_input_param('rfreq2', rfreq2)
        
        # Convert all inputs to Decimal and store as private attributes
        self._m1 = self._to_decimal(m1)
        self._m2 = self._to_decimal(m2)
        self._r1 = self._to_decimal(r1)
        self._r2 = self._to_decimal(r2)
        self._r_o = self._to_decimal(r_o)
        self._rfreq1 = self._to_decimal(rfreq1)
        self._rfreq2 = self._to_decimal(rfreq2)
        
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
        
    @property
    def rfreq1(self):
        """Get the rotational frequency of first body."""
        return self._rfreq1
        
    @rfreq1.setter
    def rfreq1(self, value):
        """Set the rotational frequency of first body and recalculate properties."""
        self._rfreq1 = self._to_decimal(value)
        self._calculate_properties()
        
    @property
    def rfreq2(self):
        """Get the rotational frequency of second body."""
        return self._rfreq2
        
    @rfreq2.setter
    def rfreq2(self, value):
        """Set the rotational frequency of second body and recalculate properties."""
        self._rfreq2 = self._to_decimal(value)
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
        
        # Total moment of inertia for an orbital system:
        # Calculated about the axis perpendicular to the orbital plane through the barycenter.
        # Includes:
        #   - Spin inertia of each body (modeled as solid spheres)
        #   - Orbital inertia due to each mass orbiting the barycenter
        #
        # I_total = I_spin1 + m1 * r1^2 + I_spin2 + m2 * r2^2
        # Where:
        #   - I_spin = (2/5) * m * r^2 (solid sphere)
        #   - r1 and r2 are distances from barycenter

        # 1. Spin (intrinsic) moments for spherical bodies
        body1_spin = Decimal('2') / Decimal('5') * self.m1 * self.r1**2
        body2_spin = Decimal('2') / Decimal('5') * self.m2 * self.r2**2

        # 2. Distances from barycenter
        r1_barycenter = (self.m2 * self.r_o) / (self.m1 + self.m2)
        r2_barycenter = (self.m1 * self.r_o) / (self.m1 + self.m2)

        # 3. Orbital contributions via parallel axis theorem
        body1_total = body1_spin + self.m1 * r1_barycenter**2
        body2_total = body2_spin + self.m2 * r2_barycenter**2

        # 4. Total moment of inertia
        self._properties['moment_of_inertia'] = body1_total + body2_total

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
        # NOTE: the incorrectly named rotational frequency has been preserved 
        self._properties['rotational_frequency'] = Decimal('1') / self._properties['orbital_period']
        self._properties['orbital_frequency'] = self._properties['rotational_frequency']
        
        # Angular velocity (ω = 2π/T)
        self._properties['angular_velocity'] = (
            Decimal('2') * constants.PI / self._properties['orbital_period']
        )
        
        # Orbital velocity for circular orbit
        # v = sqrt(G*(m1+m2)/r)
        self._properties['orbital_velocity'] = (
            (constants.G * (self.m1 + self.m2) / self.r_o).sqrt()
        )
        
        # Rotational frequencies for individual bodies
        self._properties['rotational_frequency_body1'] = self.rfreq1
        self._properties['rotational_frequency_body2'] = self.rfreq2
        
        # Rotational angular velocities (ω = 2πf)
        angular_velocity1 = Decimal('2') * constants.PI * self.rfreq1
        angular_velocity2 = Decimal('2') * constants.PI * self.rfreq2
        
        # Store these angular velocities as properties
        self._properties['Rang1'] = angular_velocity1
        self._properties['Rang2'] = angular_velocity2
        
        # Calculate and store rotational periods (T = 1/f) for non-zero frequencies
        if self.rfreq1 > Decimal('0'):
            self._properties['Rperiod1'] = Decimal('1') / self.rfreq1
        else:
            self._properties['Rperiod1'] = Decimal('0')  # Zero indicates no rotation
            
        if self.rfreq2 > Decimal('0'):
            self._properties['Rperiod2'] = Decimal('1') / self.rfreq2
        else:
            self._properties['Rperiod2'] = Decimal('0')  # Zero indicates no rotation
        
        # Calculate and store equatorial rotational velocities (v = ω * r)
        self._properties['Rvel1'] = angular_velocity1 * self.r1
        self._properties['Rvel2'] = angular_velocity2 * self.r2
        
        # Rotational kinetic energy for each body (K_rot = 1/2 * I * ω²)
        rot_energy1 = Decimal('0.5') * body1_spin * angular_velocity1**2
        rot_energy2 = Decimal('0.5') * body2_spin * angular_velocity2**2
        
        # Orbital kinetic energy
        orbital_kinetic_energy = (
            Decimal('0.5') * self._properties['reduced_mass'] *
            self._properties['orbital_velocity']**2
        )
        
        # Total kinetic energy (orbital + rotational)
        self._properties['kinetic_energy'] = orbital_kinetic_energy + rot_energy1 + rot_energy2
        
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
        
        # Method 2: Virial theorem for orbital energy (should equal method 1 for circular orbits)
        orbital_energy = -constants.G * self.m1 * self.m2 / (Decimal('2') * self.r_o)
        
        # Total energy includes both orbital energy and rotational energy contributions
        self._properties['total_energy'] = orbital_energy + (self._properties['kinetic_energy'] - orbital_kinetic_energy)
        
        # System density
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
        
        # f_from_1N - frequency resulting from 1N of torque for 1s about axis of least resistance
        # Angular acceleration from 1N·m torque: α = torque/I = 1/I
        # After 1s, angular velocity ω = α·t = 1/I
        # Frequency f = ω/(2π) = 1/(2π·I)
        self._properties['f_from_1N'] = Decimal('1') / (Decimal('2') * constants.PI * self._properties['moment_of_inertia'])
        
        # V from 1N - velocity resulting from 1N of torque for 1s about axis of least resistance
        # Using the angular velocity ω = 1/I calculated above
        # For orbital system, find the maximum distance from barycenter as the edge
        # This is the distance to the furthest body plus its radius
        distance_to_body1 = self._properties['barycenter_distance_from_body1']
        distance_to_body2 = self.r_o - distance_to_body1
        
        max_distance = max(distance_to_body1 + self.r1, distance_to_body2 + self.r2)
        
        # Linear velocity at edge: v = ω·r = max_distance/I
        self._properties['v_from_1N'] = max_distance / self._properties['moment_of_inertia']
        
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
        print(f"RFreq1: {self._format_output(self._to_decimal(self._input_params.get('rfreq1', '0')))} Hz")
        print(f"RFreq2: {self._format_output(self._to_decimal(self._input_params.get('rfreq2', '0')))} Hz")
        
        # Basic properties
        print(f"Total Mass: {self._format_output(self._properties['total_mass'])} kg")
        print(f"Surface Area: {self._format_output(self._properties['surface_area'])} m²")
        print(f"Volume: {self._format_output(self._properties['volume'])} m³")
        print(f"Moment Of Inertia: {self._format_output(self._properties['moment_of_inertia'])} kg·m²")
        print(f"Density: {self._format_output(self._properties['density'])} kg/m³")
    
        # Motion properties
        print(f"Orbital Frequency: {self._format_output(self._properties['orbital_frequency'])} Hz")
        #print(f"Orbital Frequency: {self._format_output(self._properties['rotational_frequency'])} Hz") #deprecated
        print(f"Orbital Period: {self._format_output(self._properties['period'])} s")
        print(f"Orbital Angular Velocity: {self._format_output(self._properties['angular_velocity'])} rad/s")
        print(f"Orbital Path Velocity: {self._format_output(self._properties['orbital_velocity'])} m/s")
        
        # Individual body rotation properties
        print(f"Body 1 Rotational Period: {self._format_output(self._properties['Rperiod1'])} s")
        print(f"Body 1 Angular Velocity: {self._format_output(self._properties['Rang1'])} rad/s")
        print(f"Body 1 Equatorial Velocity: {self._format_output(self._properties['Rvel1'])} m/s")
        print(f"Body 2 Rotational Period: {self._format_output(self._properties['Rperiod2'])} s")
        print(f"Body 2 Angular Velocity: {self._format_output(self._properties['Rang2'])} rad/s")
        print(f"Body 2 Equatorial Velocity: {self._format_output(self._properties['Rvel2'])} m/s")
    
        # Gravitational properties
        print(f"Schwarzschild Radius: {self._format_output(self._properties['schwarzschild_radius'])} m")
        time_dilation = self._properties['gravitational_time_dilation']
        print(f"Gravitational Time Dilation: {time_dilation:.50e} (dimensionless)")
    
        # Energy properties - always show in this order
        print(f"Total Potential Energy: {self._format_output(self._properties['potential_energy'])} J")
        print(f"Total Kinetic Energy: {self._format_output(self._properties['kinetic_energy'])} J")
        print(f"Total Energy: {self._format_output(self._properties['total_energy'])} J")
    
        # Harmonic properties
        print(f"Vibrational Frequency: {self._format_output(self._properties['vibrational_frequency'])} Hz")
        
        # 1N Torque Response
        print(f"Frequency from 1N·m Torque (1s): {self._format_output(self._properties.get('f_from_1N', Decimal('0')))} Hz")
        print(f"Velocity from 1N·m Torque (1s): {self._format_output(self._properties.get('v_from_1N', Decimal('0')))} m/s")