# Real-Time Cost Throttling Middleware

## Objective
Traditional web applications rate limit users by "Requests Per Minute" (RPM). In the AI world, this is extremely dangerous. One user might send 10 requests containing 10 words, costing you $0.01. Another user might send 2 requests containing massive 100,000-token PDFs, costing you $5.00 instantly!

AI applications must be rate-limited by **Cost Per Minute**.

## Instructions
1. Open `throttler.py`.
2. Notice the `MockRedis` class. In production, you would use a real Redis server to track costs across multiple web servers.
3. Implement `check_and_update_limit(user_id, input_tokens, output_tokens)`.
4. Calculate the cost of the current request. Use the provided variables (`cost_per_1k_input` and `cost_per_1k_output`). Don't forget the math—the rates are per 1,000 tokens!
5. Fetch the user's current spent amount from `self.redis`.
6. **The Logic**:
   - If `current_spent + new_cost` strictly exceeds `self.limit_usd` ($0.05), the request must be blocked. **Return `False`** and do NOT update the database.
   - If the cost is within the limit, update the user's balance in `self.redis` and **return `True`**.
7. Run tests using `pytest` to verify your math and state logic works!

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_throttler.py
```
