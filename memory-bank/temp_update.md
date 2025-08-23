[2025-03-30 07:05:45] - Identified issues in inertia_frequency_comparison.py charts:
1. Moment of inertia is not included in the comparison tables output
2. The "Additional Point" uses fixed values (mass=1e20, radius=1e10) for all reference systems
3. Charts are getting data directly from UniformSphere objects, not from the tables

These issues explain why the four reference points appear colinear but along a different slope from other points in the combined velocity chart. A new version should include moment of inertia in tables and ensure all data flows from uniform_sphere.py calculations to both tables and charts.
