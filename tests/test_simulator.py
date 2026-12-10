"""Tests de base et de non-régression pour simulateur_routier."""

from simulateur_routier import Road, RoadNetwork, SimulationResult, TrafficSimulation, Vehicle


def test_network_and_vehicles():
    net = RoadNetwork()
    net.add_road(Road("A1", length_m=1000.0, speed_limit_kmh=90.0, lanes=2))
    net.add_vehicle(Vehicle("V1", road_name="A1", max_speed_kmh=120.0))
    net.add_vehicle(Vehicle("V2", road_name="A1", max_speed_kmh=70.0))
    assert net.summary() == {"roads": 1, "vehicles": 2}
    assert len(net.vehicles_on_road("A1")) == 2


def test_simulation_run_respects_limits():
    net = RoadNetwork()
    net.add_road(Road("Urbaine", length_m=500.0, speed_limit_kmh=50.0, lanes=2))
    v1 = Vehicle("V1", road_name="Urbaine", max_speed_kmh=100.0)
    v2 = Vehicle("V2", road_name="Urbaine", max_speed_kmh=40.0)
    net.add_vehicle(v1)
    net.add_vehicle(v2)

    sim = TrafficSimulation(net)
    res = sim.run(steps=5, dt_seconds=2.0)

    assert isinstance(res, SimulationResult)
    assert res.steps_executed == 5
    assert res.total_time_s == 10.0
    assert v1.speed_kmh <= 50.0
    assert v2.speed_kmh == 40.0
    assert res.total_distance_m > 0
    assert res.average_speed_kmh == 45.0


def test_congestion_detection():
    net = RoadNetwork()
    net.add_road(Road("Pont", length_m=1000.0, speed_limit_kmh=80.0, lanes=1))
    net.add_vehicle(Vehicle("V1", road_name="Pont"))
    net.add_vehicle(Vehicle("V2", road_name="Pont"))

    sim = TrafficSimulation(net, congestion_threshold_per_lane=2.0)
    res = sim.run(steps=2, dt_seconds=1.0)
    assert "Pont" in res.congested_roads
    assert res.average_speed_kmh == 52.0
