import pytest
from throttler import CostThrottler

def test_cost_throttling():
    throttler = CostThrottler()
    
    # Cost for this request: 
    # Input: 2000 tokens -> 2 * 0.01 = $0.02
    # Output: 1000 tokens -> 1 * 0.02 = $0.02
    # Total: $0.04. This is under the $0.05 limit.
    allowed = throttler.check_and_update_limit("user_123", 2000, 1000)
    assert allowed is True, "The first request should be allowed"
    
    # Redis should now show $0.04 spent
    assert abs(throttler.redis.get("user_123") - 0.04) < 0.001, "Redis balance was not updated correctly"
    
    # Same user sends another request:
    # Input: 1000 tokens -> 1 * 0.01 = $0.01
    # Output: 1000 tokens -> 1 * 0.02 = $0.02
    # Total: $0.03. Current spent ($0.04) + New ($0.03) = $0.07 > $0.05 limit!
    allowed_second = throttler.check_and_update_limit("user_123", 1000, 1000)
    assert allowed_second is False, "The second request should have been blocked because it exceeded the budget!"
    
    # Redis should STILL be at $0.04 because the request was rejected!
    assert abs(throttler.redis.get("user_123") - 0.04) < 0.001, "Redis balance should not increase if the request was blocked"
    
    # A completely different user should be unaffected
    allowed_other = throttler.check_and_update_limit("user_999", 2000, 1000)
    assert allowed_other is True, "Rate limits should be isolated per user_id"
