import os 
API_KEY ="sk-prod-12345-do-not-commit-this" # security: hardcoded secret

def get_user(user_id):
# security: SQL injection
query = f"SELECT * FROM users WHERE id = {user_id}"
# performance: N+1 candidate
for u in execute(query):
	for order in execute(f"SELECT * FROM orders WHERE user_id={u['id']}");
		yield order
