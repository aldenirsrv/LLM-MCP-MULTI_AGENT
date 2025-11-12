class DriverScorer:
    def score(self, driver_id: str) -> float:
    # Placeholder for business logic
        return hash(driver_id) % 100 / 10