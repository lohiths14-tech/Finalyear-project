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

import io
import os
import random

from locust import HttpUser, between, task

# ─────────────────────────────────────────────────────────────────────────────
# Test Image Generation
# ─────────────────────────────────────────────────────────────────────────────


def generate_synthetic_leaf_image():
    """Generate a synthetic leaf image for testing."""
    import numpy as np
    
    # Create a green leaf-like image
    img = np.zeros((512, 512, 3), dtype=np.uint8)
    
    # Random leaf shape (approximate)
    center_x, center_y = 256, 256
    for y in range(512):
        for x in range(512):
            dist = ((x - center_x) ** 2 + (y - center_y) ** 2) ** 0.5
            if dist < 150:
                # Green leaf color with some variation
                img[y, x] = [
                    random.randint(50, 100),  # Blue
                    random.randint(100, 180),  # Green
                    random.randint(20, 60),    # Red
                ]
    
    return img


def generate_synthetic_field_image():
    """Generate a synthetic field image for testing."""
    import numpy as np
    
    # Create a field-like image with multiple patches
    img = np.zeros((512, 512, 3), dtype=np.uint8)
    
    # Add multiple leaf patches
    for _ in range(5):
        x = random.randint(50, 450)
        y = random.randint(50, 450)
        size = random.randint(80, 150)
        
        for dy in range(-size, size):
            for dx in range(-size, size):
                if dx * dx + dy * dy < size * size:
                    px = min(max(x + dx, 0), 511)
                    py = min(max(y + dy, 0), 511)
                    img[py, px] = [
                        random.randint(50, 100),
                        random.randint(100, 180),
                        random.randint(20, 60),
                    ]
    
    return img


# ─────────────────────────────────────────────────────────────────────────────
# Locust User Classes
# ─────────────────────────────────────────────────────────────────────────────


class ApiUser(HttpUser):
    abstract = True

    def on_start(self):
        api_key = os.environ.get("TEST_API_KEY")
        if api_key:
            self.client.headers.update({"X-API-Key": api_key})


class AgriPulseUser(ApiUser):
    """
    Simulates a real user interacting with AgriPulse.
    
    Tasks:
    1. View landing page (50% of requests)
    2. Upload leaf image for analysis (30%)
    3. Upload field image for analysis (15%)
    4. View scan history (5%)
    """
    
    # Wait between 2-5 seconds between tasks
    wait_time = between(2, 5)
    
    # Minimum number of users
    min_users = 10
    
    @task(30)
    def analyze_leaf(self):
        """Upload and analyze a leaf image."""
        img = generate_synthetic_leaf_image()
        
        # Convert to PNG bytes
        import cv2
        _, buffer = cv2.imencode('.png', img)
        png_bytes = buffer.tobytes()
        
        files = {"file": ("leaf.png", io.BytesIO(png_bytes), "image/png")}
        
        with self.client.post(
            "/api/v1/analyze/leaf",
            files=files,
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status {response.status_code}")
    
    @task(15)
    def analyze_field(self):
        """Upload and analyze a field image."""
        img = generate_synthetic_field_image()
        
        # Convert to PNG bytes
        import cv2
        _, buffer = cv2.imencode('.png', img)
        png_bytes = buffer.tobytes()
        
        files = {"file": ("field.png", io.BytesIO(png_bytes), "image/png")}
        
        with self.client.post(
            "/api/v1/analyze/field",
            files=files,
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status {response.status_code}")
    
    @task(5)
    def view_history(self):
        """View scan history."""
        with self.client.get(
            "/api/v1/history",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status {response.status_code}")
    
    @task(5)
    def view_health(self):
        """View health endpoint (lightweight)."""
        with self.client.get(
            "/api/v1/health",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status {response.status_code}")
    
    @task(5)
    def view_metrics(self):
        """View Prometheus metrics (lightweight)."""
        with self.client.get(
            "/api/v1/metrics",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status {response.status_code}")


class HeavyUser(ApiUser):
    """
    User that performs more intensive operations.
    
    Used to test backend resilience under load.
    """
    
    wait_time = between(1, 3)
    
    @task(50)
    def analyze_leaf_batch(self):
        """Batch leaf analysis (simulates mobile app queue)."""
        for _ in range(3):
            img = generate_synthetic_leaf_image()
            import cv2
            _, buffer = cv2.imencode('.png', img)
            
            files = {"file": ("leaf.png", io.BytesIO(buffer.tobytes()), "image/png")}
            
            self.client.post(
                "/api/v1/analyze/leaf",
                files=files,
            )
