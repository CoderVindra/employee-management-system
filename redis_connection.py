import redis

def create_redis_client():
    return redis.Redis(
        host="localhost",
        port=6379,
        db=0,
        decode_responses=True
    )

def create_connection_pool():
    pool = redis.ConnectionPool(
        host="localhost",
        port=6379,
        db=0,
        decode_responses=True,
        max_connections=20
    )

    return redis.Redis(connection_pool=pool)

try:
    # client = create_redis_client()
    client = create_connection_pool()

    if client:
        print("Successfully connected to redis")

    client.set("employee:110", "Ajay")
    print(client.get("employee:110"))

    # client.set("employee:101", "Amit")
    # print(client.get("employee:101"))
    # print(client.delete("employee:101"))
    # print(client.exists("employee:101"))

    # # Set the actual json response from the api to redis cache
    # import json

    # employee = {
    #     "id": 101,
    #     "name": "Rudra",
    #     "email": "rudra@gmail.com",
    #     "department": "IT"
    # }

    # json_data = json.dumps(employee)

    # client.set("employee:102", json_data)

    # # Retrieve the employee
    # employee_data = client.get("employee:102")
    # print(type(employee_data))

    # employee = json.loads(employee_data)

    # print(employee)

except Exception as e:
    print(f"Redis connection failed. Error : {str(e)}")

