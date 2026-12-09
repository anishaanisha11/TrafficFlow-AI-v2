
from shared.schemas import (
    TrafficSnapshot,
    TrafficData,
    DecisionData,
    HealthData,
    RoadData,
    CameraData
)


def generate_mock_data(counter: int = 1):

    roads = []

    road_ids = ["N", "S", "E", "W"]

    for index, road_id in enumerate(road_ids):

        vehicle_count = 20 + (counter * 5) + (index * 3)

        road = RoadData(
            road_id=road_id,
            vehicle_count=vehicle_count,
            queue_count=vehicle_count // 2,
            average_wait_seconds=40 + counter * 2,
            traffic_flow_per_minute=12 + index,
            road_occupancy_percent=min(50 + counter * 2, 95),
            downstream_blocked=False,
            data_valid=True
        )

        roads.append(road)

    return TrafficSnapshot(
        traffic=TrafficData(
            session_id="demo_01",
            junction_id="J001",
            timestamp_s=float(counter * 2),
            data_valid=True,
            roads=roads
        ),

        decision=DecisionData(
            session_id="demo_01",
            junction_id="J001",
            timestamp_s=float(counter * 2),
            plan_id="PLAN_B",
            status="advisory",
            validation_status="passed",
            fallback_required=False,
            reason="Simulated traffic demand"
        ),

        health=HealthData(
            mode="simulation",
            cameras=[
                CameraData(
                    camera_id="CAM01",
                    status="online"
                )
            ]
        )
    )
