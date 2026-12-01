#!/usr/bin/env python3
"""
Locust load test configuration for AgriPulse 2.0.

Usage:
    locust -f backend/scripts/load_test.py --headless -u 100 -r 10 --run-time 2m

This test simulates:
- Realistic user flows (landing, scanning, viewing history)
- Mixed leaf and field analysis requests
- Concurrent users with think time
"""

import os
from pathlib import Path

from locust import HttpUser, between, task

# Read fixtures once so image generation cannot block Locust's event loop.
SAMPLES = Path(__file__).resolve().parents[2] / "frontend" / "public" / "samples"
LEAF_IMAGE = (SAMPLES / "sample_healthy.jpg").read_bytes()
FIELD_IMAGE = (SAMPLES / "sample_field.jpg").read_bytes()


class ApiUser(HttpUser):
    abstract = True

    def on_start(self):
        api_key = os.environ.get("TEST_API_KEY")
        if api_key:
            self.client.headers.update({"X-API-Key": api_key})

    def upload(self, scan_type, image):
        self.client.post(
            f"/api/v1/analyze/{scan_type}",
            files={"file": (f"{scan_type}.jpg", image, "image/jpeg")},
        )


class AgriPulseUser(ApiUser):
    """Scan, browse history and check system health with realistic think time."""

    wait_time = between(2, 5)

    @task(30)
    def analyze_leaf(self):
        self.upload("leaf", LEAF_IMAGE)

    @task(15)
    def analyze_field(self):
        self.upload("field", FIELD_IMAGE)

    @task(5)
    def view_history(self):
        self.client.get("/api/v1/history")

    @task(5)
    def view_health(self):
        self.client.get("/api/v1/health")

    @task(5)
    def view_metrics(self):
        self.client.get("/api/v1/metrics")


class HeavyUser(ApiUser):
    """Upload batches of leaf images, as when draining a mobile queue."""

    wait_time = between(1, 3)

    @task
    def analyze_leaf_batch(self):
        for _ in range(3):
            self.upload("leaf", LEAF_IMAGE)
