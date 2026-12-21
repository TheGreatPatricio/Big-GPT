from engine.coordinates import neighbors

def test_origin_has_six_unique_neighbors():
    ns=neighbors((0,0))
    assert len(ns)==6 and len(set(ns))==6

def test_neighbors_are_axial_unit_steps():
    assert set(neighbors((0,0)))=={(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)}
