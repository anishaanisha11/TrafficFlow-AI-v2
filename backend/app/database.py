
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "trafficflow_db"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD")
    )


def save_traffic_data(snapshot):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        for road in snapshot.traffic.roads:
            cursor.execute(
                """
                INSERT INTO traffic_history (
                    session_id, junction_id, timestamp_s,
                    road_id, vehicle_count, queue_count,
                    average_wait_seconds, traffic_flow_per_minute,
                    road_occupancy_percent, downstream_blocked, data_valid
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    snapshot.traffic.session_id,
                    snapshot.traffic.junction_id,
                    snapshot.traffic.timestamp_s,
                    road.road_id,
                    road.vehicle_count,
                    road.queue_count,
                    road.average_wait_seconds,
                    road.traffic_flow_per_minute,
                    road.road_occupancy_percent,
                    road.downstream_blocked,
                    road.data_valid
                )
            )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def get_traffic_history(limit=100):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT
                session_id,
                junction_id,
                timestamp_s,
                road_id,
                vehicle_count,
                queue_count,
                average_wait_seconds,
                traffic_flow_per_minute,
                road_occupancy_percent,
                downstream_blocked,
                data_valid
            FROM traffic_history
            ORDER BY id DESC
            LIMIT %s
            """,
            (limit,)
        )

        rows = cursor.fetchall()

        columns = [column.name for column in cursor.description]

        return [
            dict(zip(columns, row))
            for row in rows
        ]

    finally:
        cursor.close()
        connection.close()

