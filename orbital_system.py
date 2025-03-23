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
    
    def __init__(self, m1, m2, r1, r2, r_o):
        """
        Initialize a uniform orbital system.
        
        Args:
            m1: Mass of first body (kg)
            m2: Mass of second body (kg)
            r1: Radius of first body (m)
            r2: Radius of second body (m)
            r_o: Orbital radius - distance between centers of mass (m)
        """
        super().__init__()
        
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
        
        # Gravitational force between the two bodies (F = G*m1*m2/r^2)
        self._properties['gravitational_force'] = (
            constants.G * self.m1 * self.m2 / (self.r_o * self.r_o)
        )
        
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
        
        # Moment of inertia approximation for the system
        # I = μ * r_o^2
        self._properties['moment_of_inertia'] = (
            self._properties['reduced_mass'] * self.r_o**2
        )
        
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
        
        # Surface gravity of each body
        # g = G*m/r^2
        self._properties['surface_gravity_body1'] = (
            constants.G * self.m1 / (self.r1 * self.r1)
        )
        self._properties['surface_gravity_body2'] = (
            constants.G * self.m2 / (self.r2 * self.r2)
        )
        
        # Gravity at max radius (approximation at r_o)
        self._properties['gravity_at_max_radius'] = (
            constants.G * (self.m1 + self.m2) / (self.r_o**2)
        )
        
        # Barycenter (center of mass) distance from m1
        # r_b1 = (m2*r_o)/(m1+m2)
        self._properties['barycenter_distance_from_body1'] = (
            self.m2 * self.r_o / (self.m1 + self.m2)
        )
        
        # Total energy of the system (kinetic + potential)
        # E = -G*m1*m2/(2*r)  (for circular orbit)
        self._properties['total_energy'] = (
            -constants.G * self.m1 * self.m2 / (Decimal('2') * self.r_o)
        )
        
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
        time_dilation_factor = Decimal('1') - (
            Decimal('2') * constants.G * self._properties['total_mass'] /
            (self.r_o * constants.SPEED_OF_LIGHT ** 2)
        )
        # Ensure we don't try to take square root of negative number
        if time_dilation_factor > Decimal('0'):
            self._properties['gravitational_time_dilation'] = time_dilation_factor.sqrt()
        else:
            self._properties['gravitational_time_dilation'] = Decimal('0')
        
        # Vibrational frequency approximation
        # Using orbital frequency as a proxy for the system's "vibration"
        self._properties['vibrational_frequency'] = self._properties['rotational_frequency']