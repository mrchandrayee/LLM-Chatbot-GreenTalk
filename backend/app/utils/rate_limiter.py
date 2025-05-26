import time
from typing import Dict, Any
from collections import defaultdict, deque

class RateLimiter:
    def __init__(self):
        self.requests = defaultdict(deque)
        self.limits = {
            'requests_per_minute': 60,
            'requests_per_hour': 1000
        }
    
    def is_allowed(self, user_id: str) -> bool:
        """Check if user is within rate limits"""
        current_time = time.time()
        user_requests = self.requests[user_id]
        
        # Remove requests older than 1 hour
        while user_requests and user_requests[0] < current_time - 3600:
            user_requests.popleft()
        
        # Check hourly limit
        if len(user_requests) >= self.limits['requests_per_hour']:
            return False
        
        # Check minute limit
        minute_requests = sum(1 for req_time in user_requests if req_time > current_time - 60)
        if minute_requests >= self.limits['requests_per_minute']:
            return False
        
        # Add current request
        user_requests.append(current_time)
        return True
    
    def get_remaining_requests(self, user_id: str) -> Dict[str, int]:
        """Get remaining requests for user"""
        current_time = time.time()
        user_requests = self.requests[user_id]
        
        # Clean old requests
        while user_requests and user_requests[0] < current_time - 3600:
            user_requests.popleft()
        
        minute_requests = sum(1 for req_time in user_requests if req_time > current_time - 60)
        hour_requests = len(user_requests)
        
        return {
            'remaining_per_minute': max(0, self.limits['requests_per_minute'] - minute_requests),
            'remaining_per_hour': max(0, self.limits['requests_per_hour'] - hour_requests)
        }
